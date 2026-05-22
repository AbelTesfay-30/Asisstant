from dataclasses import dataclass


@dataclass(slots=True)
class LeadScoreBreakdown:
    budget_probability: float
    hiring_intent: float
    growth_signal: float
    engagement_activity: float
    technical_fit: float
    urgency: float

    @property
    def total(self) -> float:
        weights = {
            "budget_probability": 0.20,
            "hiring_intent": 0.18,
            "growth_signal": 0.16,
            "engagement_activity": 0.12,
            "technical_fit": 0.22,
            "urgency": 0.12,
        }
        return round(
            (self.budget_probability * weights["budget_probability"])
            + (self.hiring_intent * weights["hiring_intent"])
            + (self.growth_signal * weights["growth_signal"])
            + (self.engagement_activity * weights["engagement_activity"])
            + (self.technical_fit * weights["technical_fit"])
            + (self.urgency * weights["urgency"]),
            3,
        )


def compute_lead_score(
    *,
    activity_score: float,
    buying_signals: list[dict],
    relevance_score: float,
    company_size: str | None,
) -> LeadScoreBreakdown:
    budget_probability = 0.75 if company_size in {"11-50", "51-200", "201-500"} else 0.55
    hiring_intent = min(1.0, 0.45 + (0.1 * len([s for s in buying_signals if s["type"] == "hiring"])))
    growth_signal = min(1.0, 0.35 + (0.1 * len(buying_signals)))
    engagement_activity = min(1.0, activity_score / 10.0)
    technical_fit = max(0.2, min(1.0, relevance_score))
    urgency = min(1.0, 0.4 + (0.08 * len([s for s in buying_signals if s["strength"] > 0.7])))
    return LeadScoreBreakdown(
        budget_probability=budget_probability,
        hiring_intent=hiring_intent,
        growth_signal=growth_signal,
        engagement_activity=engagement_activity,
        technical_fit=technical_fit,
        urgency=urgency,
    )

