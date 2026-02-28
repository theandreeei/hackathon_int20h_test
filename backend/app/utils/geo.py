from __future__ import annotations

import math
from typing import Any

from ..exceptions import AppError
from ..tax_profiles import NY_TAX_PROFILES

NY_BOUNDS = {
    "minLatitude": 40.18,
    "maxLatitude": 45.1,
    "minLongitude": -79.9,
    "maxLongitude": -71.3,
}


def haversine_km(a_lat: float, a_lon: float, b_lat: float, b_lon: float) -> float:
    earth_radius_km = 6371.0
    d_lat = math.radians(b_lat - a_lat)
    d_lon = math.radians(b_lon - a_lon)
    lat1 = math.radians(a_lat)
    lat2 = math.radians(b_lat)

    h = (
        math.sin(d_lat / 2) ** 2
        + math.cos(lat1) * math.cos(lat2) * math.sin(d_lon / 2) ** 2
    )
    return 2 * earth_radius_km * math.asin(math.sqrt(h))


def assert_within_new_york(latitude: float, longitude: float) -> None:
    within = (
        NY_BOUNDS["minLatitude"] <= latitude <= NY_BOUNDS["maxLatitude"]
        and NY_BOUNDS["minLongitude"] <= longitude <= NY_BOUNDS["maxLongitude"]
    )
    if not within:
        raise AppError(
            "Coordinates are outside the supported New York State bounds.",
            422,
            {
                "latitude": latitude,
                "longitude": longitude,
                "supportedBounds": NY_BOUNDS,
            },
        )


def find_nearest_tax_profile(latitude: float, longitude: float) -> tuple[dict[str, Any], float]:
    assert_within_new_york(latitude, longitude)
    best = NY_TAX_PROFILES[0]
    best_distance = haversine_km(latitude, longitude, best["latitude"], best["longitude"])

    for profile in NY_TAX_PROFILES[1:]:
        distance = haversine_km(latitude, longitude, profile["latitude"], profile["longitude"])
        if distance < best_distance:
            best = profile
            best_distance = distance

    return best, best_distance
