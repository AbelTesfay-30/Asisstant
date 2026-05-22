from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.discovery_agent import LeadDiscoveryAgent
from app.agents.matching_agent import PortfolioMatchingAgent
from app.agents.scoring_agent import LeadScoringAgent
from app.schemas.leads import LeadCreate


class LeadPipelineState(TypedDict, total=False):
    lead: LeadCreate
    pain_points: list[str]
    buying_signals: list[dict]
    summary: str
    matches: list[dict]
    lead_score: float
    relevance_score: float


def build_lead_pipeline(session: AsyncSession):
    discovery = LeadDiscoveryAgent()
    matching = PortfolioMatchingAgent()
    scoring = LeadScoringAgent()
    graph = StateGraph(LeadPipelineState)

    async def discovery_node(state: LeadPipelineState) -> LeadPipelineState:
        output = await discovery.analyze(state["lead"])
        return {
            "pain_points": output.pain_points,
            "buying_signals": output.buying_signals,
            "summary": output.summary,
        }

    async def matching_node(state: LeadPipelineState) -> LeadPipelineState:
        matches = await matching.run(
            session,
            industry=state["lead"].industry,
            role_title=state["lead"].role_title,
            pain_points=state["pain_points"],
        )
        best = matches[0] if matches else None
        return {
            "matches": [
                {"service_name": item.service_name, "score": item.score, "rationale": item.rationale}
                for item in matches
            ],
            "relevance_score": best.score if best else 0.4,
        }

    async def scoring_node(state: LeadPipelineState) -> LeadPipelineState:
        score = await scoring.run(
            activity_score=state["lead"].activity_score,
            buying_signals=state["buying_signals"],
            relevance_score=state["relevance_score"],
            company_size=state["lead"].company_size,
        )
        return {"lead_score": score.total}

    graph.add_node("discover", discovery_node)
    graph.add_node("match", matching_node)
    graph.add_node("score", scoring_node)
    graph.add_edge(START, "discover")
    graph.add_edge("discover", "match")
    graph.add_edge("match", "score")
    graph.add_edge("score", END)
    return graph.compile()

