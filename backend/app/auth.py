"""OIDC/JWKS bearer-token verification.

Configure this module with a real identity provider before enabling patient
routes. It deliberately fails closed when issuer/audience/JWKS settings are
missing. Never accept a client-supplied account ID as identity.
"""
import os
from functools import lru_cache

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import PyJWKClient
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import AuditEvent, PatientAccount

bearer = HTTPBearer(auto_error=False)


@lru_cache(maxsize=1)
def _jwks_client() -> PyJWKClient:
    url = os.getenv("AUTH_JWKS_URL")
    if not url:
        raise RuntimeError("AUTH_JWKS_URL is not configured")
    return PyJWKClient(url, cache_keys=True, lifespan=300)


def verified_identity(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> dict:
    issuer = os.getenv("AUTH_ISSUER")
    audience = os.getenv("AUTH_AUDIENCE")
    if not issuer or not audience or not os.getenv("AUTH_JWKS_URL"):
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Patient authentication is not configured.",
        )
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise HTTPException(status_code=401, detail="Bearer token required.")
    try:
        signing_key = _jwks_client().get_signing_key_from_jwt(credentials.credentials)
        claims = jwt.decode(
            credentials.credentials,
            signing_key.key,
            algorithms=["RS256", "ES256"],
            audience=audience,
            issuer=issuer,
            options={"require": ["exp", "iat", "sub", "iss", "aud"]},
        )
        if not isinstance(claims.get("sub"), str) or not claims["sub"]:
            raise jwt.InvalidTokenError("Missing subject")
        return claims
    except Exception as exc:
        raise HTTPException(status_code=401, detail="Invalid or expired access token.") from exc


def get_current_account(
    request: Request,
    claims: dict = Depends(verified_identity),
    db: Session = Depends(get_db),
) -> PatientAccount:
    """Resolve a verified external identity to an internal patient account."""
    subject = claims["sub"]
    account = db.scalar(select(PatientAccount).where(PatientAccount.auth_subject == subject))
    if account is None:
        account = PatientAccount(auth_subject=subject)
        db.add(account)
        db.commit()
        db.refresh(account)
    if not account.is_active:
        raise HTTPException(status_code=403, detail="This account is inactive.")
    route = request.scope.get("route")
    route_template = getattr(route, "path", "/unknown")
    db.add(AuditEvent(
        account_id=account.id,
        event_type=f"{request.method} {route_template}",
        request_id=(request.headers.get("x-request-id") or "")[:64] or None,
    ))
    db.commit()
    return account
