from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.agents.learning_agent import LearningAgent
from app.api.deps import CurrentUserDep, SessionDep
from app.db.models import ConversationEvent, FollowUpTask, InteractionType, Lead, LearningFeedback
from app.schemas.crm import (
    ConversationEventCreate,
    ConversationEventRead,
    FollowUpTaskRead,
    LearningFeedbackCreate,
)


router = APIRouter()


@router.get("/followups", response_model=list[FollowUpTaskRead])
async def list_followups(session: SessionDep, current_user: CurrentUserDep) -> list[FollowUpTaskRead]:
    tasks = list(
        (
            await session.scalars(
                select(FollowUpTask)
                .where(FollowUpTask.owner_id == current_user.user_id)
                .order_by(FollowUpTask.due_at.asc())
            )
        ).all()
    )
    return [
        FollowUpTaskRead(
            id=task.id,
            lead_id=task.lead_id,
            due_at=task.due_at,
            reason=task.reason,
            suggested_action=task.suggested_action,
            status=task.status,
        )
        for task in tasks
    ]


@router.get("/leads/{lead_id}/events", response_model=list[ConversationEventRead])
async def list_events(lead_id: str, session: SessionDep, current_user: CurrentUserDep) -> list[ConversationEventRead]:
    lead = await session.get(Lead, lead_id)
    if not lead or lead.owner_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    events = list(
        (
            await session.scalars(
                select(ConversationEvent)
                .where(ConversationEvent.lead_id == lead.id)
                .order_by(ConversationEvent.created_at.desc())
            )
        ).all()
    )
    return [
        ConversationEventRead(
            id=event.id,
            lead_id=event.lead_id,
            event_type=event.event_type.value,
            actor=event.actor,
            content=event.content,
            summary=event.summary,
            created_at=event.created_at,
        )
        for event in events
    ]


@router.post("/leads/{lead_id}/events", response_model=ConversationEventRead, status_code=status.HTTP_201_CREATED)
async def create_event(
    lead_id: str,
    payload: ConversationEventCreate,
    session: SessionDep,
    current_user: CurrentUserDep,
) -> ConversationEventRead:
    lead = await session.get(Lead, lead_id)
    if not lead or lead.owner_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    event = ConversationEvent(
        lead_id=lead.id,
        event_type=InteractionType(payload.event_type),
        actor=payload.actor,
        content=payload.content,
        summary=payload.summary,
    )
    session.add(event)
    await session.commit()
    await session.refresh(event)
    return ConversationEventRead(
        id=event.id,
        lead_id=event.lead_id,
        event_type=event.event_type.value,
        actor=event.actor,
        content=event.content,
        summary=event.summary,
        created_at=event.created_at,
    )


@router.post("/feedback", status_code=status.HTTP_202_ACCEPTED)
async def create_feedback(
    payload: LearningFeedbackCreate,
    session: SessionDep,
    current_user: CurrentUserDep,
) -> dict[str, str]:
    lead = await session.get(Lead, payload.lead_id)
    if not lead or lead.owner_id != current_user.user_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    feedback = LearningFeedback(
        lead_id=lead.id,
        owner_id=current_user.user_id,
        outcome=payload.outcome,
        message_style=payload.message_style,
        service_pitched=payload.service_pitched,
        notes=payload.notes,
    )
    session.add(feedback)
    await session.flush()
    await LearningAgent().learn(session, feedback)
    await session.commit()
    return {"message": "Learning feedback stored"}

