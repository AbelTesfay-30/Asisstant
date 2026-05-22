from app.services.lead_scoring import LeadScoreBreakdown, compute_lead_score


class LeadScoringAgent:
    async def run(
        self,
        *,
        activity_score: float,
        buying_signals: list[dict],
        relevance_score: float,
        company_size: str | None,
    ) -> LeadScoreBreakdown:
        return compute_lead_score(
            activity_score=activity_score,
            buying_signals=buying_signals,
            relevance_score=relevance_score,
            company_size=company_size,
        )

