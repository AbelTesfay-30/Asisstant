from datetime import datetime
from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import selectinload

from app.agents.crm_memory_agent import CrmMemoryAgent
from app.agents.followup_agent import FollowUpAgent
from app.api.deps import CurrentUserDep, SessionDep
from app.db.models import AuditLog, FollowUpTask, Lead, LeadSignal, PipelineStage
from app.schemas.leads import DiscoveryRequest, LeadCreate, LeadRead, LeadUpdateStage
from app.workflows.lead_pipeline import build_lead_pipeline


router = APIRouter()


def _serialize_lead(lead: Lead) -> LeadRead:
    return LeadRead(
        id=lead.id,
        full_name=lead.full_name,
        headline=lead.headline,
        role_title=lead.role_title,
        company_name=lead.company_name,
        company_website=lead.company_website,
        linkedin_url=lead.linkedin_url,
        location=lead.location,
        industry=lead.industry,
        company_size=lead.company_size,
        activity_score=lead.activity_score,
        buying_signal_summary=lead.buying_signal_summary,
        detected_pain_points=lead.detected_pain_points,
        relevance_score=lead.relevance_score,
        lead_score=lead.lead_score,
        stage=lead.stage.value,
        status_reason=lead.status_reason,
        tags=lead.tags,
        last_contacted_at=lead.last_contacted_at,
        next_follow_up_at=lead.next_follow_up_at,
        created_at=lead.created_at,
        updated_at=lead.updated_at,
        signals=[
            {
                "signal_type": signal.signal_type,
                "signal_strength": signal.signal_strength,
                "description": signal.description,
                "metadata": signal.signal_metadata,
            }
            for signal in lead.signals
        ],
    )


@router.get("", response_model=list[LeadRead])
async def list_leads(session: SessionDep, current_user: CurrentUserDep) -> list[LeadRead]:
    query = (
        select(Lead)
        .options(selectinload(Lead.signals))
        .where(Lead.owner_id == current_user.user_id)
        .order_by(Lead.lead_score.desc(), Lead.created_at.desc())
    )
    leads = list((await session.scalars(query)).unique().all())
    return [_serialize_lead(lead) for lead in leads]


@router.post("", response_model=LeadRead, status_code=status.HTTP_201_CREATED)
async def create_lead(payload: LeadCreate, session: SessionDep, current_user: CurrentUserDep) -> LeadRead:
    workflow = build_lead_pipeline(session)
    result = await workflow.ainvoke({"lead": payload})

    lead = Lead(
        owner_id=current_user.user_id,
        full_name=payload.full_name,
        headline=payload.headline,
        role_title=payload.role_title,
        company_name=payload.company_name,
        company_website=payload.company_website,
        linkedin_url=payload.linkedin_url,
        location=payload.location,
        industry=payload.industry,
        company_size=payload.company_size,
        activity_score=payload.activity_score,
        buying_signal_summary=result.get("summary", ""),
        detected_pain_points=result.get("pain_points", []),
        discovery_source=payload.discovery_source,
        enrichment=payload.enrichment | {"recent_activity": payload.recent_activity, "notes": payload.notes},
        relevance_score=result.get("relevance_score", 0.0),
        lead_score=result.get("lead_score", 0.0),
        status_reason=(result.get("matches", [{}])[0] or {}).get("rationale", ""),
    )
    session.add(lead)
    await session.flush()

    for signal in result.get("buying_signals", []):
        session.add(
            LeadSignal(
                lead_id=lead.id,
                signal_type=signal["type"],
                signal_strength=signal["strength"],
                description=signal["description"],
                signal_metadata={},
            )
        )

    session.add(
        AuditLog(
            owner_id=current_user.user_id,
            action="lead.created",
            entity_type="lead",
            entity_id=str(lead.id),
            payload={"full_name": lead.full_name, "company_name": lead.company_name},
        )
    )
    CrmMemoryAgent().store_lead_memory(
        str(lead.id),
        f"{lead.full_name} at {lead.company_name}. {lead.buying_signal_summary}",
        {"industry": lead.industry or "", "score": lead.lead_score},
    )
    await session.commit()
    lead = await session.scalar(select(Lead).options(selectinload(Lead.signals)).where(Lead.id == lead.id))
    if lead is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found after creation")
    return _serialize_lead(lead)


@router.post("/discover", response_model=list[LeadRead])
async def discover_leads(
    payload: DiscoveryRequest,
    session: SessionDep,
    current_user: CurrentUserDep,
) -> list[LeadRead]:
    created: list[LeadRead] = []
    for lead in payload.lead_inputs:
        created.append(await create_lead(lead, session, current_user))
    return created


@router.patch("/{lead_id}/stage", response_model=LeadRead)
async def update_lead_stage(
    lead_id: UUID,
    payload: LeadUpdateStage,
    session: SessionDep,
    current_user: CurrentUserDep,
) -> LeadRead:
    lead = await session.get(Lead, lead_id)
    if not lead or lead.owner_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")

    lead.stage = PipelineStage(payload.stage)
    lead.status_reason = payload.reason
    if lead.stage == PipelineStage.contacted:
        from datetime import timezone

        lead.last_contacted_at = datetime.now(timezone.utc)
    if lead.stage in {PipelineStage.replied, PipelineStage.meeting_booked}:
        due_at, reason = FollowUpAgent().suggest(lead)
        session.add(
            FollowUpTask(
                lead_id=lead.id,
                owner_id=current_user.user_id,
                due_at=due_at,
                reason=reason,
                suggested_action="Review response and prepare a value-led follow-up or booking message.",
            )
        )

    session.add(
        AuditLog(
            owner_id=current_user.user_id,
            action="lead.stage_updated",
            entity_type="lead",
            entity_id=str(lead.id),
            payload={"stage": payload.stage, "reason": payload.reason},
        )
    )
    await session.commit()
    lead = await session.scalar(select(Lead).options(selectinload(Lead.signals)).where(Lead.id == lead.id))
    if lead is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found after update")
    return _serialize_lead(lead)


@router.get("/stats/summary")
async def lead_summary(session: SessionDep, current_user: CurrentUserDep) -> dict[str, int]:
    active = await session.scalar(
        select(func.count()).select_from(Lead).where(Lead.owner_id == current_user.user_id)
    )
    follow_ups = await session.scalar(
        select(func.count()).select_from(FollowUpTask).where(FollowUpTask.owner_id == current_user.user_id)
    )
    return {"active_leads": active or 0, "follow_ups": follow_ups or 0}
