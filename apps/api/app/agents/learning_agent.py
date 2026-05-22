from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.crm_memory_agent import CrmMemoryAgent
from app.db.models import LearningFeedback


class LearningAgent:
    def __init__(self) -> None:
        self.memory = CrmMemoryAgent()

    async def learn(self, _: AsyncSession, feedback: LearningFeedback) -> None:
        text = (
            f"Outcome={feedback.outcome}; style={feedback.message_style}; "
            f"service={feedback.service_pitched}; notes={feedback.notes}"
        )
        self.memory.store_learning(
            str(feedback.id),
            text,
            {"outcome": feedback.outcome, "service": feedback.service_pitched, "style": feedback.message_style},
        )

