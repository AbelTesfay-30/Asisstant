from dataclasses import dataclass

from app.schemas.leads import LeadCreate


@dataclass(slots=True)
class DiscoveryOutput:
    pain_points: list[str]
    buying_signals: list[dict]
    summary: str


class LeadDiscoveryAgent:
    async def analyze(self, lead: LeadCreate) -> DiscoveryOutput:
        pain_points: list[str] = []
        buying_signals: list[dict] = []
        activity = " ".join(lead.recent_activity).lower()
        headline = f"{lead.headline} {lead.role_title}".lower()

        if any(keyword in activity for keyword in ["hiring", "growing", "scale", "recruit"]):
            buying_signals.append({"type": "hiring", "strength": 0.82, "description": "Visible hiring or team growth signal"})
            pain_points.append("hiring scale")
        if any(keyword in activity for keyword in ["manual", "process", "ops", "workflow"]):
            buying_signals.append({"type": "operations", "strength": 0.76, "description": "Operational inefficiency or workflow pain"})
            pain_points.append("manual workflows")
        if "recruit" in headline or "talent" in headline:
            pain_points.append("candidate screening load")
        if "founder" in headline or "ceo" in headline:
            buying_signals.append({"type": "decision_maker", "strength": 0.9, "description": "Economic buyer or founder-level contact"})

        if not pain_points:
            pain_points = ["workflow bottlenecks"]
        summary = (
            f"{lead.full_name} at {lead.company_name} shows signals around {', '.join(pain_points[:2])}. "
            "This lead should be handled with human-reviewed, low-volume outreach."
        )
        return DiscoveryOutput(pain_points=pain_points, buying_signals=buying_signals, summary=summary)

