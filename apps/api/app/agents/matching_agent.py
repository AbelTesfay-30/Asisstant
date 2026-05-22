from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import ServiceOffering
from app.services.matching import MatchResult, match_services


class PortfolioMatchingAgent:
    async def run(
        self,
        session: AsyncSession,
        *,
        industry: str | None,
        role_title: str,
        pain_points: list[str],
    ) -> list[MatchResult]:
        offerings = list((await session.scalars(select(ServiceOffering))).all())
        return match_services(
            offerings=offerings,
            industry=industry,
            role_title=role_title,
            detected_pain_points=pain_points,
        )

