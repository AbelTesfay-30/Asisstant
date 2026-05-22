from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class LeadSignalRead(BaseModel):
    signal_type: str
    signal_strength: float
    description: str
    metadata: dict = Field(default_factory=dict)


class LeadRead(BaseModel):
    id: UUID
    full_name: str
    headline: str
    role_title: str
    company_name: str
    company_website: str | None = None
    linkedin_url: str | None = None
    location: str | None = None
    industry: str | None = None
    company_size: str | None = None
    activity_score: float
    buying_signal_summary: str
    detected_pain_points: list[str]
    relevance_score: float
    lead_score: float
    stage: str
    status_reason: str
    tags: list[str]
    last_contacted_at: datetime | None = None
    next_follow_up_at: datetime | None = None
    created_at: datetime
    updated_at: datetime
    signals: list[LeadSignalRead] = Field(default_factory=list)


class LeadCreate(BaseModel):
    full_name: str
    headline: str = ""
    role_title: str = ""
    company_name: str
    company_website: str | None = None
    linkedin_url: str | None = None
    location: str | None = None
    industry: str | None = None
    company_size: str | None = None
    discovery_source: str = "manual"
    activity_score: float = 0.0
    enrichment: dict = Field(default_factory=dict)
    notes: str = ""
    recent_activity: list[str] = Field(default_factory=list)


class LeadUpdateStage(BaseModel):
    stage: str
    reason: str = ""


class DiscoveryRequest(BaseModel):
    search_brief: str
    roles: list[str] = Field(default_factory=list)
    industries: list[str] = Field(default_factory=list)
    company_sizes: list[str] = Field(default_factory=list)
    regions: list[str] = Field(default_factory=list)
    service_focus: list[str] = Field(default_factory=list)
    lead_inputs: list[LeadCreate] = Field(default_factory=list)


class RecommendationRead(BaseModel):
    lead_id: UUID
    lead_name: str
    company_name: str
    best_service: str
    why_now: str
    next_action: str
    priority: str

