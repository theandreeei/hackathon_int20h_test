from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    database_url: str = "postgresql+asyncpg://betterme:betterme@localhost:5432/betterme"
    jwt_secret: str = "supersecret"
    admin_email: str = "admin@example.com"
    admin_password: str = "password"
    cors_origins: list[str] | None = None


def _parse_cors_origins(raw: str | None) -> list[str]:
    if not raw:
        return ["http://localhost:3000"]
    return [part.strip() for part in raw.split(",") if part.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings(
        database_url=os.getenv(
            "DATABASE_URL",
            "postgresql+asyncpg://betterme:betterme@localhost:5432/betterme",
        ),
        jwt_secret=os.getenv("JWT_SECRET", "supersecret"),
        admin_email=os.getenv("ADMIN_EMAIL", "admin@example.com"),
        admin_password=os.getenv("ADMIN_PASSWORD", "password"),
        cors_origins=_parse_cors_origins(os.getenv("CORS_ORIGINS")),
    )
