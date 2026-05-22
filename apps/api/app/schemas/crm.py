from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class FollowUpTaskRead(BaseModel):
    id: UUID
    lead_id: UUID
    due_at: datetime
    reason: str
    suggested_action: str
    status: str


class ConversationEventRead(BaseModel):
    id: UUID
    lead_id: UUID
    event_type: str
    actor: str
    content: str
    summary: str
    created_at: datetime


class ConversationEventCreate(BaseModel):
    event_type: str = "note"
    actor: str = "user"
    content: str
    summary: str = ""


class LearningFeedbackCreate(BaseModel):
    lead_id: UUID
    outcome: str
    message_style: str = ""
    service_pitched: str = ""
    notes: str = ""

