from typing import Annotated

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import AuthContext, get_current_user, security_scheme
from app.db.session import get_session


SessionDep = Annotated[AsyncSession, Depends(get_session)]
TokenDep = Annotated[HTTPAuthorizationCredentials | None, Depends(security_scheme)]


async def resolve_current_user(token: TokenDep) -> AuthContext:
    return await get_current_user(token)


CurrentUserDep = Annotated[AuthContext, Depends(resolve_current_user)]
