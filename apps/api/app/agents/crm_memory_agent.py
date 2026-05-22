from app.services.vector_memory import VectorMemoryService


class CrmMemoryAgent:
    def __init__(self) -> None:
        self.memory = VectorMemoryService()

    def store_lead_memory(self, lead_id: str, text: str, metadata: dict) -> None:
        self.memory.upsert("lead", lead_id, text, metadata)

    def store_learning(self, feedback_id: str, text: str, metadata: dict) -> None:
        self.memory.upsert("learning", feedback_id, text, metadata)

