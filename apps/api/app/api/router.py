from fastapi import APIRouter

from app.api.routes import analytics, crm, health, leads, outreach, recommendations, settings


api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(leads.router, prefix="/leads", tags=["leads"])
api_router.include_router(outreach.router, prefix="/outreach", tags=["outreach"])
api_router.include_router(crm.router, prefix="/crm", tags=["crm"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
api_router.include_router(recommendations.router, prefix="/recommendations", tags=["recommendations"])
api_router.include_router(settings.router, prefix="/settings", tags=["settings"])

