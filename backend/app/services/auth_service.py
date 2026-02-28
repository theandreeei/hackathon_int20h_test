from __future__ import annotations

from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from ..config import get_settings
from ..exceptions import AppError

settings = get_settings()
_ADMIN_PASSWORD_HASH = bcrypt.hashpw(settings.admin_password.encode("utf-8"), bcrypt.gensalt())


def login_admin(email: str, password: str) -> dict[str, str]:
    if email != settings.admin_email:
        raise AppError("Invalid credentials.", 401)

    if not bcrypt.checkpw(password.encode("utf-8"), _ADMIN_PASSWORD_HASH):
        raise AppError("Invalid credentials.", 401)

    payload = {
        "email": email,
        "exp": datetime.now(timezone.utc) + timedelta(hours=12),
    }
    token = jwt.encode(payload, settings.jwt_secret, algorithm="HS256")
    return {"accessToken": token}


def verify_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=["HS256"])
    except jwt.PyJWTError as exc:
        raise AppError("Invalid or expired token.", 401) from exc

    if not isinstance(payload, dict) or "email" not in payload:
        raise AppError("Invalid token payload.", 401)

    return payload
