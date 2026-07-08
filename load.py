"""
load.py
Writes the transformed DataFrame into PostgreSQL.
Reads the connection string from the DB_URL environment variable (see .env.example).
"""

import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv()


def load(df: pd.DataFrame, table_name: str = "weather_hourly") -> None:
    db_url = os.getenv("DB_URL")
    if not db_url:
        raise RuntimeError("DB_URL is not set. Copy .env.example to .env and fill it in.")

    engine = create_engine(db_url)
    df.to_sql(table_name, engine, if_exists="append", index=False)
    print(f"Loaded {len(df)} rows into '{table_name}'")


if __name__ == "__main__":
    from extract import extract
    from transform import transform

    load(transform(extract()))
