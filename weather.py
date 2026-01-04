from datetime import datetime
from zoneinfo import ZoneInfo


class MissingData(Exception):
    pass


def ms_to_kmh(value):
    return round(value * 3.6, 1)


def require(details, key, label):
    if key not in details:
        raise MissingData(f"{label} data unavailable")
    return details[key]


def estimate_gust(wind_kmh):
    """
    Conservative gust estimate when gust data is unavailable.
    """
    return round(wind_kmh * 1.6, 1)


def wind_chill(temp_c, wind_kmh):
    if temp_c > 10 or wind_kmh < 4.8:
        return temp_c
    return round(
        13.12
        + 0.6215 * temp_c
        - 11.37 * (wind_kmh ** 0.16)
        + 0.3965 * temp_c * (wind_kmh ** 0.16),
        1
    )


def classify_conditions(data):
    """
    Risk-weighted classification:
    - Only true hazards trigger 'Poor idea'
    - Cold/discomfort alone gives 'OK idea'
    """

    # Hard safety stops
    if data["wind_speed"] > 45:
        return "Poor idea"
    if data["wind_gust"] > 65:
        return "Poor idea"
    if data["wind_chill"] < -5:
        return "Poor idea"

    # Marginal / uncomfortable but acceptable
    if (
        data["wind_speed"] >= 20
        or data["wind_gust"] >= 35
        or data["temperature"] <= 10
        or data["precipitation"] >= 0.5
        or data["wind_chill"] <= 5
    ):
        return "OK idea"

    return "Great idea"


def select_closest_timeseries(timeseries):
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
