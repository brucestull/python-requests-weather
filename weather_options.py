# weather_options.py
"""Location, temperature unit and download code shared by the scripts."""

import argparse
import os

import requests
from dotenv import load_dotenv

load_dotenv()

FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def get_unit():
    """Return "C" or "F" from --unit, then TEMP_UNIT, then the default C."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "-u",
        "--unit",
        type=str.upper,
        choices=["C", "F"],
        help="temperature unit (default: TEMP_UNIT in .env, or C)",
    )
    unit = parser.parse_args().unit or os.getenv("TEMP_UNIT") or "C"
    unit = unit.strip().upper()
    if unit not in ("C", "F"):
        raise SystemExit(f"❌ TEMP_UNIT must be C or F, not '{unit}'.")
    return unit


def convert_temp(celsius, unit):
    """Convert a Celsius temperature to the chosen unit."""
    if unit == "F":
        return round(celsius * 9 / 5 + 32, 2)
    return celsius


def get_coordinates():
    """Return (latitude, longitude) from COORDINATES, e.g. "39.96, -83.00"."""
    text = os.getenv("COORDINATES", "")
    if not text.strip():
        raise SystemExit("❌ No location set. See 'Save your location' in README.md.")
    try:
        lat, lon = (float(part) for part in text.strip(" ()").split(","))
    except ValueError:
        raise SystemExit("❌ COORDINATES must look like: 39.96, -83.00") from None
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        raise SystemExit(
            "❌ COORDINATES must be latitude (-90 to 90), "
            "then longitude (-180 to 180)."
        )
    return lat, lon


def fetch_forecast():
    """Download the 5-day forecast, always in Celsius.

    Errors stop the script with a failing exit code. They never show the
    request URL, because it contains the API key and the location.
    """
    lat, lon = get_coordinates()
    params = {
        "lat": lat,
        "lon": lon,
        "appid": os.getenv("OPEN_WEATHER_API_KEY"),
        "units": "metric",
    }
    try:
        response = requests.get(FORECAST_URL, params=params, timeout=30)
        data = response.json()
    except requests.RequestException as error:
        raise SystemExit(
            f"❌ Could not get the forecast ({type(error).__name__})."
        ) from None
    if response.status_code != 200:
        message = data.get("message", "Failed to retrieve data")
        raise SystemExit(f"❌ Error: {message}")
    return data


def print_noon_forecast(data, unit):
    """Print one forecast per day (at 12:00 UTC)."""
    city = data["city"]
    print(f"Weather forecast for {city['name']}, {city['country']}:\n")
    for forecast in data["list"]:
        if "12:00:00" in forecast["dt_txt"]:
            date = forecast["dt_txt"].split()[0]
            temp = convert_temp(forecast["main"]["temp"], unit)
            description = forecast["weather"][0]["description"]
            print(f"{date}: {temp}°{unit}, {description}")
