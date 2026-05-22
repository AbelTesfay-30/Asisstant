from collections.abc import AsyncIterator

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import get_settings
from app.db.base import Base
from app.db.models import ServiceOffering


settings = get_settings()
engine = create_async_engine(settings.postgres_url, future=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


async def get_session() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session


async def create_db_and_seed() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with SessionLocal() as session:
        existing = await session.scalar(select(ServiceOffering.id).limit(1))
        if existing:
            return

        session.add_all(
            [
                ServiceOffering(
                    slug="ai-resume-builder",
                    name="AI Resume/CV Builder Systems",
                    description="Intelligent CV generation and optimization flows for job seekers or education platforms.",
                    pain_points=["manual CV reviews", "low application quality", "career services scale issues"],
                    ideal_customer_profile={"industries": ["education", "hrtech"], "company_sizes": ["11-200"]},
                ),
                ServiceOffering(
                    slug="scholarship-matching",
                    name="Scholarship Matching Platforms",
                    description="Student-focused AI systems for application qualification, scholarship fit, and guidance.",
                    pain_points=["application complexity", "student drop-off", "manual eligibility review"],
                    ideal_customer_profile={"industries": ["education", "nonprofit"], "company_sizes": ["11-500"]},
                ),
                ServiceOffering(
                    slug="recruitment-automation",
                    name="AI Recruitment Automation",
                    description="AI workflows for candidate screening, job matching, and recruiting operations.",
                    pain_points=["manual candidate screening", "high recruiter load", "slow hiring ops"],
                    ideal_customer_profile={"industries": ["hr", "staffing", "saas"], "company_sizes": ["11-1000"]},
                ),
                ServiceOffering(
                    slug="custom-chatbots",
                    name="Custom AI Chatbots",
                    description="Support, sales, and internal AI assistants connected to business systems.",
                    pain_points=["support bottlenecks", "slow response times", "knowledge fragmentation"],
                    ideal_customer_profile={"industries": ["saas", "agency", "services"], "company_sizes": ["1-500"]},
                ),
                ServiceOffering(
                    slug="mvp-development",
                    name="Startup MVP Engineering",
                    description="Full-stack MVP design and engineering for SaaS and AI startup teams.",
                    pain_points=["need to ship fast", "limited in-house engineering", "prototype to production gap"],
                    ideal_customer_profile={"industries": ["startup", "saas"], "company_sizes": ["1-50"]},
                ),
            ]
        )
        await session.commit()

