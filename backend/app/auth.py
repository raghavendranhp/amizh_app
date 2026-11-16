from functools import lru_cache
from uuid import UUID

import httpx
import jwt

from .config import settings
from .errors import ApiError


def provider_base() -> str:
    url = settings().supabase_url
    if url is None:
        raise ApiError(503, "AUTH_UNAVAILABLE", "Authentication is unavailable.")
    return f"{str(url).rstrip('/')}/auth/v1"


@lru_cache
def key_set(issuer: str) -> jwt.PyJWKClient:
    return jwt.PyJWKClient(
        f"{issuer}/.well-known/jwks.json", lifespan=300, timeout=4,
    )


def verify_token(token: str) -> UUID:
    issuer = provider_base()
    try:
        header = jwt.get_unverified_header(token)
        if header.get("alg") not in {"ES256", "RS256"} or not header.get("kid"):
            raise jwt.InvalidTokenError()
        key = key_set(issuer).get_signing_key_from_jwt(token)
        claims = jwt.decode(token, key.key, algorithms=[key.algorithm_name],
                            audience=settings().auth_audience, issuer=issuer,
                            options={"require": ["exp", "sub", "iss", "aud"]})
        return UUID(claims["sub"])
    except jwt.PyJWKClientConnectionError:
        raise ApiError(503, "AUTH_UNAVAILABLE", "Authentication is unavailable.") from None
    except (jwt.PyJWTError, ValueError, TypeError):
        raise ApiError(401, "INVALID_SESSION", "Sign in again to continue.") from None


def provider_request(method: str, path: str, *, token: str | None = None, **kwargs):
    config = settings()
    key = config.supabase_publishable_key if token else config.supabase_service_role_key
    if key is None:
        raise ApiError(503, "AUTH_UNAVAILABLE", "Authentication is unavailable.")
    credential = key.get_secret_value()
    try:
        return httpx.request(method, f"{provider_base()}/{path}", timeout=8, headers={
            "apikey": credential, "Authorization": f"Bearer {token or credential}",
        }, **kwargs)
    except httpx.HTTPError:
        raise ApiError(503, "AUTH_UNAVAILABLE", "Authentication is unavailable.") from None


def verified_signup(subject: UUID, token: str) -> bool:
    response = provider_request("GET", "user", token=token)
    if response.status_code >= 500:
        raise ApiError(503, "AUTH_UNAVAILABLE", "Authentication is unavailable.")
    if not response.is_success:
        return False
    identity = response.json()
    return (
        identity.get("id") == str(subject) and bool(identity.get("email_confirmed_at"))
        and not identity.get("invited_at")
        and identity.get("app_metadata", {}).get("provider") == "email"
    )


def invite_teacher(email: str) -> UUID:
    origin = settings().app_origin
    if origin is None:
        raise ApiError(503, "AUTH_UNAVAILABLE", "Authentication is unavailable.")
    response = provider_request("POST", "invite", params={
        "redirect_to": f"{str(origin).rstrip('/')}/verify",
    }, json={"email": email})
    if response.is_success:
        return UUID(response.json()["id"])
    if 400 <= response.status_code < 500:
        # Recover a provider invitation after a network failure or local rollback.
        # Provider-owned invitation metadata is authoritative here.
        for page in range(1, 21):
            users = provider_request("GET", "admin/users", params={"page": page, "per_page": 100})
            if not users.is_success:
                break
            records = users.json()["users"]
            for identity in records:
                if str(identity.get("email", "")).casefold() == email.casefold():
                    if identity.get("invited_at"):
                        return UUID(identity["id"])
                    raise ApiError(409, "ACCOUNT_EXISTS", "An account already uses that email.")
            if len(records) < 100:
                break
        raise ApiError(409, "INVITE_NOT_ACCEPTED", "The teacher invitation could not be created.")
    raise ApiError(503, "AUTH_UNAVAILABLE", "Authentication is unavailable.")
