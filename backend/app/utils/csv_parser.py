from __future__ import annotations

import csv
import io

from ..exceptions import AppError


def _parse_number(value: str | None, field: str, row_index: int) -> float:
    try:
        number = float(value)  # type: ignore[arg-type]
    except (TypeError, ValueError) as exc:
        raise AppError(f"CSV row {row_index}: invalid {field}", 400) from exc
    return number


def _read_first_present(record: dict[str, str | None], keys: tuple[str, ...]) -> str | None:
    for key in keys:
        if key in record and record.get(key) is not None:
            return record.get(key)
    return None


def parse_orders_csv(data: bytes) -> list[dict[str, float | str]]:
    text = data.decode("utf-8")
    reader = csv.DictReader(io.StringIO(text))
    rows: list[dict[str, float | str]] = []

    for index, record in enumerate(reader, start=2):
        latitude_raw = _read_first_present(record, ("latitude", "lat"))
        longitude_raw = _read_first_present(record, ("longitude", "lon"))
        subtotal_raw = _read_first_present(record, ("subtotal",))
        timestamp_raw = _read_first_present(record, ("timestamp",))

        rows.append(
            {
                "latitude": _parse_number(latitude_raw, "latitude", index),
                "longitude": _parse_number(longitude_raw, "longitude", index),
                "subtotal": _parse_number(subtotal_raw, "subtotal", index),
                "timestamp": (timestamp_raw or "").strip(),
            }
        )

    return rows
