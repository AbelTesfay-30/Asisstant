from fastapi import APIRouter
from sqlalchemy import select

from app.api.deps import CurrentUserDep, SessionDep
from app.db.models import Lead
from app.schemas.leads import RecommendationRead


router = APIRouter()


@router.get("", response_model=list[RecommendationRead])
async def get_recommendations(session: SessionDep, current_user: CurrentUserDep) -> list[RecommendationRead]:
    leads = list(
        (
            await session.scalars(
                select(Lead)
                .where(Lead.owner_id == current_user.user_id)
                .order_by(Lead.lead_score.desc())
                .limit(5)
            )
        ).all()
    )
    return [
        RecommendationRead(
            lead_id=lead.id,
            lead_name=lead.full_name,
            company_name=lead.company_name,
            best_service=lead.status_reason.split(" aligns because")[0] if " aligns because" in lead.status_reason else "AI Workflow Automation",
            why_now=lead.buying_signal_summary,
            next_action="Review the draft and personalize the first line before sending manually.",
            priority="high" if lead.lead_score >= 0.75 else "medium",
        )
        for lead in leads
    ]

