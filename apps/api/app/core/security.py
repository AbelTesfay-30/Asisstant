from collections.abc import Mapping
from functools import lru_cache
from typing import Any

import httpx
from fastapi import HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

from app.core.config import get_settings


security_scheme = HTTPBearer(auto_error=False)


class AuthContext(dict[str, Any]):
    @property
    def user_id(self) -> str:
        return str(self.get("sub", "demo-user"))


@lru_cache(maxsize=1)
def _jwks_client() -> str:
    return get_settings().clerk_jwks_url


async def get_current_user(
    credentials: HTTPAuthorizationCredentials | None,
) -> AuthContext:
    settings = get_settings()
    if not credentials:
        return AuthContext(sub="demo-user", email="demo@example.com", org_id="demo-org")

    token = credentials.credentials
    if not settings.clerk_jwks_url:
        return AuthContext(sub="demo-user", email="demo@example.com", org_id="demo-org")

    async with httpx.AsyncClient(timeout=10.0) as client:
        jwks = (await client.get(_jwks_client())).json()

    try:
        unverified = jwt.get_unverified_header(token)
        key = _find_signing_key(jwks, unverified.get("kid"))
        payload = jwt.decode(
            token,
            key,
            algorithms=["RS256"],
            audience=settings.jwt_audience,
            issuer=settings.jwt_issuer or None,
        )
        return AuthContext(payload)
    except JWTError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token",
        ) from exc


def _find_signing_key(jwks: Mapping[str, Any], kid: str | None) -> dict[str, Any]:
    for key in jwks.get("keys", []):
        if key.get("kid") == kid:
            return key
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Signing key not found")

