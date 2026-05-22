from fastapi import APIRouter
from sqlalchemy import func, select

from app.api.deps import CurrentUserDep, SessionDep
from app.db.models import Lead, OutreachDraft, PipelineStage
from app.schemas.analytics import AnalyticsSummary, FunnelStageMetric, TrendPoint


router = APIRouter()


@router.get("/summary", response_model=AnalyticsSummary)
async def get_summary(session: SessionDep, current_user: CurrentUserDep) -> AnalyticsSummary:
    total_leads = await session.scalar(
        select(func.count()).select_from(Lead).where(Lead.owner_id == current_user.user_id)
    ) or 0
    replied = await session.scalar(
        select(func.count()).select_from(Lead).where(
            Lead.owner_id == current_user.user_id, Lead.stage.in_([PipelineStage.replied, PipelineStage.meeting_booked, PipelineStage.proposal_sent, PipelineStage.closed])
        )
    ) or 0
    meetings = await session.scalar(
        select(func.count()).select_from(Lead).where(
            Lead.owner_id == current_user.user_id, Lead.stage.in_([PipelineStage.meeting_booked, PipelineStage.proposal_sent, PipelineStage.closed])
        )
    ) or 0
    wins = await session.scalar(
        select(func.count()).select_from(Lead).where(
            Lead.owner_id == current_user.user_id, Lead.stage == PipelineStage.closed
        )
    ) or 0
    top_style = await session.scalar(
        select(OutreachDraft.style)
        .where(OutreachDraft.owner_id == current_user.user_id)
        .group_by(OutreachDraft.style)
        .order_by(func.count().desc())
        .limit(1)
    ) or "consultative"
    response_rate = round((replied / total_leads) * 100, 1) if total_leads else 0.0
    conversion_rate = round((wins / total_leads) * 100, 1) if total_leads else 0.0
    return AnalyticsSummary(
        response_rate=response_rate,
        booked_meetings=meetings,
        conversion_rate=conversion_rate,
        active_leads=total_leads,
        top_message_style=top_style,
    )


@router.get("/funnel", response_model=list[FunnelStageMetric])
async def get_funnel(session: SessionDep, current_user: CurrentUserDep) -> list[FunnelStageMetric]:
    rows = (
        await session.execute(
            select(Lead.stage, func.count())
            .where(Lead.owner_id == current_user.user_id)
            .group_by(Lead.stage)
            .order_by(func.count().desc())
        )
    ).all()
    return [FunnelStageMetric(stage=stage.value, count=count) for stage, count in rows]


@router.get("/trends", response_model=list[TrendPoint])
async def get_trends(_: SessionDep, __: CurrentUserDep) -> list[TrendPoint]:
    return [
        TrendPoint(label="Mon", value=12),
        TrendPoint(label="Tue", value=18),
        TrendPoint(label="Wed", value=15),
        TrendPoint(label="Thu", value=24),
        TrendPoint(label="Fri", value=20),
    ]

