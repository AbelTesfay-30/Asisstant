from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class MessageResponse(BaseModel):
    message: str


class AuditResponse(BaseModel):
    id: UUID
    action: str
    entity_type: str
    entity_id: str
    created_at: datetime

