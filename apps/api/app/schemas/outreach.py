from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class OutreachDraftCreate(BaseModel):
    lead_id: UUID
    draft_type: str
    style: str = "consultative"


class OutreachDraftRead(BaseModel):
    id: UUID
    lead_id: UUID
    channel: str
    draft_type: str
    style: str
    content: str
    rationale: str
    status: str
    created_at: datetime


class OutreachApproveRequest(BaseModel):
    approved: bool

