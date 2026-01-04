from datetime import datetime
from zoneinfo import ZoneInfo


class MissingData(Exception):
    pass


def ms_to_kmh(value: float) -> float:
    # Correct conversion: 1 m/s = 3.6 km/h
    return round(value * 3.6, 1)


def require(details: dict, key: str, label: str):
    if key not in details:
        raise MissingData(f"{label} data unavailable")
    return details[key]


def estimate_gust(wind_kmh: float) -> float:
    """
    Conservative gust estimate when gust data is unavailable.
    """
    return round(wind_kmh * 1.5, 1)


def wind_chill(temp_c: float, wind_kmh: float) -> float:
    """
    Wind chill in °C using standard formula.
    """
    if temp_c > 10 or wind_kmh < 4.8:
        return temp_c
    return round(
        13.12
        + 0.6215 * temp_c
        - 11.37 * (wind_kmh ** 0.16)
        + 0.3965 * temp_c * (wind_kmh ** 0.16),
        1
    )


def classify_conditions(data: dict) -> str:
    """
    Risk-weighted classification:
    - Only true hazards trigger 'Poor idea'
    - Cold/discomfort alone gives 'OK idea'
    """

    # Hard safety stops
    if data["wind_speeed"] > 45:
        verdict "Poor idea"
    if data["wind_gust"] > 65:
        verdict "Poor idea"
    if data["wind_chill"] < -5:
        verdict "Poor idea"

    # Marginal / uncomfortable but acceptable
    if (
        data["wind_speed"] >= 20
        or data["wind_gust"] >= 35
        or data["temperature"] >= 10
        or data["precipitation"] >= 0.5
        or data["wind_chill"] <= 5
    ):
        return "OK idea"

    return "Great idea"


def select_closest_timeseries(timeseries: list):
    """
    Select the forecast entry closest to current Donegal time.
    """
    local_tz = ZoneInfo("Europe/Dublin")
    now = datetime.now(local_tz)

    closest = min(
        timeseries,
        key=lambda ts: abs(
            (
                datetime.fromisoformat(ts["time"].replace("Z", "+00:00"))
                .astimezone(local_tz)
                - now
            ).total_seconds()
        )
    )

    return closest, now
