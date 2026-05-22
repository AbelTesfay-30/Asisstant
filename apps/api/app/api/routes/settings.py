from fastapi import APIRouter
from sqlalchemy import select

from app.api.deps import CurrentUserDep, SessionDep
from app.db.models import UserPreference
from app.schemas.settings import UserPreferenceRead, UserPreferenceUpdate


router = APIRouter()


@router.get("/preferences", response_model=UserPreferenceRead)
async def get_preferences(session: SessionDep, current_user: CurrentUserDep) -> UserPreferenceRead:
    prefs = await session.scalar(
        select(UserPreference).where(UserPreference.owner_id == current_user.user_id)
    )
    if not prefs:
        return UserPreferenceRead()
    return UserPreferenceRead.model_validate(prefs)


@router.put("/preferences", response_model=UserPreferenceRead)
async def update_preferences(
    payload: UserPreferenceUpdate,
    session: SessionDep,
    current_user: CurrentUserDep,
) -> UserPreferenceRead:
    prefs = await session.get(UserPreference, current_user.user_id)
    if not prefs:
        prefs = UserPreference(owner_id=current_user.user_id)
        session.add(prefs)
    prefs.preferred_industries = payload.preferred_industries
    prefs.preferred_company_sizes = payload.preferred_company_sizes
    prefs.target_roles = payload.target_roles
    prefs.preferred_styles = payload.preferred_styles
    prefs.high_converting_services = payload.high_converting_services
    prefs.rejected_patterns = payload.rejected_patterns
    await session.commit()
    return UserPreferenceRead.model_validate(prefs)
