from __future__ import annotations


def round_currency(value: float) -> float:
    return round(value + 1e-12, 2)


def round_rate(value: float) -> float:
    return round(value + 1e-12, 5)
