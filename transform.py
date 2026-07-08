"""
transform.py
Turns the raw Open-Meteo JSON payload into a clean, tidy Pandas DataFrame:
one row per hour, with typed columns and a fetched_at timestamp.
"""

import pandas as pd


def transform(raw_json: dict) -> pd.DataFrame:
    hourly = raw_json["hourly"]

    df = pd.DataFrame({
        "forecast_time": pd.to_datetime(hourly["time"]),
        "temperature_c": hourly["temperature_2m"],
        "humidity_pct": hourly["relative_humidity_2m"],
        "precipitation_mm": hourly["precipitation"],
        "wind_speed_kmh": hourly["wind_speed_10m"],
    })

    df["fetched_at"] = pd.Timestamp.utcnow()
    df["latitude"] = raw_json["latitude"]
    df["longitude"] = raw_json["longitude"]

    # basic cleaning
    df = df.dropna(subset=["forecast_time", "temperature_c"])
    df = df.drop_duplicates(subset=["forecast_time"])
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]

    return df


if __name__ == "__main__":
    from extract import extract

    raw = extract()
    df = transform(raw)
    print(df.head())
    print(f"\n{len(df)} rows, columns: {list(df.columns)}")
