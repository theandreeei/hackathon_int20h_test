from __future__ import annotations

import re
from datetime import datetime, timezone

from ..exceptions import AppError

_NANOSECONDS_RE = re.compile(r"(\.\d{6})\d+")


def parse_datetime_input(value: str | None, *, field_name: str = "timestamp") -> datetime:
    if value is None or not str(value).strip():
        return datetime.utcnow()

    raw = str(value).strip()
    normalized = raw.replace("Z", "+00:00")
    normalized = _NANOSECONDS_RE.sub(r"\1", normalized)

    try:
        parsed = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise AppError(f"Invalid {field_name}.", 400, {"value": raw}) from exc

    if parsed.tzinfo is not None:
        parsed = parsed.astimezone(timezone.utc).replace(tzinfo=None)

    return parsed
