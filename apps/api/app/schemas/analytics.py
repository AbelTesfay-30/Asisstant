from pydantic import BaseModel


class AnalyticsSummary(BaseModel):
    response_rate: float
    booked_meetings: int
    conversion_rate: float
    active_leads: int
    top_message_style: str


class FunnelStageMetric(BaseModel):
    stage: str
    count: int


class TrendPoint(BaseModel):
    label: str
    value: float

