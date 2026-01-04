from flask import Flask, render_template
import requests
import logging

from flask_caching import Cache
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from weather import (
    require,
    ms_to_kmh,
    estimate_gust,
    wind_chill,
    classify_conditions,
    select_closest_timeseries,
    MissingData,
)

logging.basicConfig(level=logging.INFO)

app = Flask(__name__)

cache = Cache(app, config={
    "CACHE_TYPE": "SimpleCache",
    "CACHE_DEFAULT_TIMEOUT": 600,
})

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["30 per minute"]
)

MET_API_URL = (
    "https://api.met.no/weatherapi/locationforecast/2.0/compact"
    "?lat=55.0343&lon=-8.1130"
)

MET_LINK = "https://www.met.ie/weather-forecast/errigal-donegal"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/forecast")
@limiter.limit("10 per minute")
def forecast():
    try:
        app.logger.info("Requesting forecast from api.met.no")

        headers = {
            "User-Agent": "ErrigalHikingApp/1.0 (contact: ian@example.com)",
            "Accept": "application/json",
        }

        r = requests.get(MET_API_URL, headers=headers, timeout=5)
        r.raise_for_status()
        payload = r.json()

        # Store raw payload for inspection
        cache.set("last_raw_payload", payload, timeout=600)

        ts, now_local = select_closest_timeseries(
            payload["properties"]["timeseries"]
        )

        details = ts["data"]["instant"]["details"]

        wind_ms = require(details, "wind_speed", "Wind speed")
        temp = require(details, "air_temperature", "Temperature")

        wind = ms_to_kmh(wind_ms)

        gust_ms = details.get("wind_speed_of_gust")
        if gust_ms is not None:
            gust = ms_to_kmh(gust_ms)
            gust_note = None
        else:
            gust = estimate_gust(wind)
            gust_note = "Estimated (gust data unavailable)"

        precip = None
        if "next_1_hours" in ts["data"]:
            precip = ts["data"]["next_1_hours"]["details"].get(
                "precipitation_amount"
            )
        elif "next_6_hours" in ts["data"]:
            precip = ts["data"]["next_6_hours"]["details"].get(
                "precipitation_amount"
            )

        if precip is None:
            raise MissingData("Precipitation data unavailable")

        wc = wind_chill(temp, wind)

        weather = {
            "wind_speed": wind,
            "wind_gust": gust,
            "gust_note": gust_note,
            "temperature": temp,
            "wind_chill": wc,
            "precipitation": precip,
            "local_time": now_local.strftime("%d %b %Y, %H:%M"),
        }

        verdict = classify_conditions(weather)

        response = render_template(
            "forecast.html",
            verdict=verdict,
            weather=weather,
            met_link=MET_LINK,
        )

        cache.set("last_good_forecast", response, timeout=600)
        return response

    except MissingData as e:
        return render_template(
            "forecast.html",
            error=str(e),
            met_link=MET_LINK,
        )

    except Exception:
        app.logger.error("Forecast fetch failed", exc_info=True)
        cached = cache.get("last_good_forecast")
        if cached:
            return cached

        return render_template(
            "forecast.html",
            error="We couldn’t get the latest data from Met Norway just now. Best to check conditions yourself before heading up.",
            met_link=MET_LINK,
        )


@app.route("/raw")
def raw():
    payload = cache.get("last_raw_payload")
    if not payload:
        return "No raw forecast data available.", 404
    return render_template("raw.html", payload=payload)


if __name__ == "__main__":
    app.run()
