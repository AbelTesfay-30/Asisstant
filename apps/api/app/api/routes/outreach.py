from uuid import UUID

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.agents.outreach_agent import OutreachGenerationAgent
from app.api.deps import CurrentUserDep, SessionDep
from app.db.models import AuditLog, Lead, OutreachDraft, OutreachStatus
from app.schemas.outreach import OutreachApproveRequest, OutreachDraftCreate, OutreachDraftRead
from app.services.safety import can_schedule_touch


router = APIRouter()


def _serialize_draft(draft: OutreachDraft) -> OutreachDraftRead:
    return OutreachDraftRead(
        id=draft.id,
        lead_id=draft.lead_id,
        channel=draft.channel,
        draft_type=draft.draft_type,
        style=draft.style,
        content=draft.content,
        rationale=draft.rationale,
        status=draft.status.value,
        created_at=draft.created_at,
    )


@router.get("", response_model=list[OutreachDraftRead])
async def list_drafts(session: SessionDep, current_user: CurrentUserDep) -> list[OutreachDraftRead]:
    drafts = list(
        (
            await session.scalars(
                select(OutreachDraft)
                .where(OutreachDraft.owner_id == current_user.user_id)
                .order_by(OutreachDraft.created_at.desc())
            )
        ).all()
    )
    return [_serialize_draft(item) for item in drafts]


@router.post("/generate", response_model=OutreachDraftRead, status_code=status.HTTP_201_CREATED)
async def generate_draft(
    payload: OutreachDraftCreate,
    session: SessionDep,
    current_user: CurrentUserDep,
) -> OutreachDraftRead:
    lead = await session.get(Lead, payload.lead_id)
    if not lead or lead.owner_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")

    allowed, reason = can_schedule_touch(lead)
    if not allowed:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=reason)

    content, rationale = await OutreachGenerationAgent().run(
        session,
        lead=lead,
        style=payload.style,
        draft_type=payload.draft_type,
    )
    draft = OutreachDraft(
        lead_id=lead.id,
        owner_id=current_user.user_id,
        draft_type=payload.draft_type,
        style=payload.style,
        content=content,
        rationale=rationale,
    )
    session.add(draft)
    await session.flush()
    session.add(
        AuditLog(
            owner_id=current_user.user_id,
            action="outreach.generated",
            entity_type="outreach_draft",
            entity_id=str(draft.id),
            payload={"lead_id": str(lead.id), "reason": reason},
        )
    )
    await session.commit()
    await session.refresh(draft)
    return _serialize_draft(draft)


@router.post("/{draft_id}/approve", response_model=OutreachDraftRead)
async def approve_draft(
    draft_id: UUID,
    payload: OutreachApproveRequest,
    session: SessionDep,
    current_user: CurrentUserDep,
) -> OutreachDraftRead:
    draft = await session.get(OutreachDraft, draft_id)
    if not draft or draft.owner_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Draft not found")

    draft.status = OutreachStatus.approved if payload.approved else OutreachStatus.archived
    session.add(
        AuditLog(
            owner_id=current_user.user_id,
            action="outreach.reviewed",
            entity_type="outreach_draft",
            entity_id=str(draft.id),
            payload={"approved": payload.approved},
        )
    )
    await session.commit()
    await session.refresh(draft)
    return _serialize_draft(draft)
