"""
extract.py
Pulls current + hourly weather data from the Open-Meteo API.
No API key required, so this runs immediately with zero signup.
Default location: Milwaukee, WI. Change LAT/LON to any city you like.
"""

import requests

LAT = 43.0389
LON = -87.9065
BASE_URL = "https://api.open-meteo.com/v1/forecast"


def extract() -> dict:
    """Call the Open-Meteo API and return the raw JSON response."""
    params = {
        "latitude": LAT,
        "longitude": LON,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
        "timezone": "America/Chicago",
    }
    resp = requests.get(BASE_URL, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    data = extract()
    print("Fetched keys:", list(data.keys()))
    print("Current weather:", data.get("current"))
