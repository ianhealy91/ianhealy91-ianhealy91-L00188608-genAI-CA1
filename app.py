from flask import Flask, render_template
import requests

app = Flask(__name__)

MET_API_URL = (
    "https://api.met.no/weatherapi/locationforecast/2.0/compact"
    "?lat=55.0343&lon=-8.1130"
)

MET_LINK = "https://www.met.ie/weather-forecast/errigal-donegal"


def classify_conditions(data):
    scores = []

    # Wind speed
    if data["wind_speed"] > 45:
        scores.append("poor")
    elif data["wind_speed"] >= 20:
        scores.append("ok")
    else:
        scores.append("great")

    # Wind gusts
    if data["wind_gust"] > 65:
        scores.append("poor")
    elif data["wind_gust"] >= 35:
        scores.append("ok")
    else:
        scores.append("great")

    # Temperature
    if data["temperature"] < 5:
        scores.append("poor")
    elif data["temperature"] <= 10:
        scores.append("ok")
    else:
        scores.append("great")

    # Precipitation
    if data["precipitation"] > 2:
        scores.append("poor")
    elif data["precipitation"] >= 0.5:
        scores.append("ok")
    else:
        scores.append("great")

    if "poor" in scores:
        return "Poor idea"
    elif "ok" in scores:
        return "OK idea"
    return "Great idea"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/forecast")
def forecast():
    try:
        headers = {
            "User-Agent": "ErrigalHikingApp/1.0 (contact: local-dev)"
        }

        response = requests.get(
            MET_API_URL,
            headers=headers,
            timeout=5
        )
        response.raise_for_status()
        data = response.json()

        ts = data["properties"]["timeseries"][0]
        details = ts["data"]["instant"]["details"]

        precipitation = 0
        if "next_1_hours" in ts["data"]:
            precipitation = ts["data"]["next_1_hours"]["details"].get(
                "precipitation_amount", 0
            )
        elif "next_6_hours" in ts["data"]:
            precipitation = ts["data"]["next_6_hours"]["details"].get(
                "precipitation_amount", 0
            )

        weather = {
            "wind_speed": details.get("wind_speed", 0),
            "wind_gust": details.get("wind_speed_of_gust", 0),
            "temperature": details.get("air_temperature", 0),
            "precipitation": precipitation,
        }

        verdict = classify_conditions(weather)

        return render_template(
            "forecast.html",
            verdict=verdict,
            weather=weather,
            raw=data,
            met_link=MET_LINK,
        )

    except Exception as e:
        print("Forecast error:", e)
        return render_template(
            "forecast.html",
            error=True,
            met_link=MET_LINK,
        )


if __name__ == "__main__":
    app.run(debug=True)
