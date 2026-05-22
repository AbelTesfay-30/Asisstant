from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Lead
from app.services.llm_gateway import get_chat_model
from app.services.prompt_library import OUTREACH_SYSTEM_PROMPT
from app.services.vector_memory import VectorMemoryService


class OutreachGenerationAgent:
    def __init__(self) -> None:
        self.memory = VectorMemoryService()

    async def run(self, _: AsyncSession, *, lead: Lead, style: str, draft_type: str) -> tuple[str, str]:
        memories = self.memory.search(
            "learning",
            f"{lead.company_name} {lead.industry or ''} {lead.detected_pain_points}",
            limit=3,
        )
        memory_context = "\n".join(item.get("text", "") for item in memories)
        prompt = f"""
{OUTREACH_SYSTEM_PROMPT}

Lead:
- Name: {lead.full_name}
- Role: {lead.role_title}
- Company: {lead.company_name}
- Industry: {lead.industry}
- Pain points: {", ".join(lead.detected_pain_points)}
- Buying signals: {lead.buying_signal_summary}
- Style: {style}
- Draft type: {draft_type}

Useful prior learnings:
{memory_context or "No prior learnings available."}
"""
        try:
            model = get_chat_model()
            response = await model.ainvoke(prompt)
            content = getattr(response, "content", str(response))
        except Exception:
            service_hint = lead.status_reason.split(" aligns because")[0] if " aligns because" in lead.status_reason else "AI workflow support"
            content = (
                f"{lead.full_name.split()[0]}, I noticed {lead.buying_signal_summary.lower()} "
                f"I work on {service_hint.lower()} for teams dealing with {', '.join(lead.detected_pain_points[:2])}. "
                "If helpful, I can share a practical approach that keeps implementation lightweight."
            )
        rationale = (
            f"Generated a {style} {draft_type} draft focused on {', '.join(lead.detected_pain_points[:2]) or 'an operational pain point'}."
        )
        return content.strip(), rationale
