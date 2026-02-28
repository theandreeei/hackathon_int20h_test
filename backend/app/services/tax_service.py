from __future__ import annotations

from ..utils.geo import find_nearest_tax_profile
from ..utils.rounding import round_currency, round_rate


def calculate_taxes(latitude: float, longitude: float, subtotal: float) -> dict:
    profile, distance_km = find_nearest_tax_profile(latitude, longitude)

    composite_tax_rate = round_rate(
        profile["stateRate"] + profile["countyRate"] + profile["cityRate"] + profile["specialRates"]
    )
    tax_amount = round_currency(subtotal * composite_tax_rate)
    total_amount = round_currency(subtotal + tax_amount)

    return {
        "compositeTaxRate": composite_tax_rate,
        "taxAmount": tax_amount,
        "totalAmount": total_amount,
        "stateRate": profile["stateRate"],
        "countyRate": profile["countyRate"],
        "cityRate": profile["cityRate"],
        "specialRates": profile["specialRates"],
        "jurisdictions": {
            "state": "NY",
            "county": profile["county"],
            "city": profile["city"],
            "lookupMethod": "nearest-profile",
            "matchedProfileCity": profile["city"],
            "distanceKm": round_currency(distance_km),
            "notes": profile.get("notes"),
        },
    }
