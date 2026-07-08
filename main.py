"""
main.py
Runs the full ETL pipeline end to end: extract -> transform -> load.

Usage:
    python main.py
"""

import logging

from extract import extract
from transform import transform
from load import load

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def main() -> None:
    try:
        logger.info("Extracting weather data from Open-Meteo...")
        raw = extract()

        logger.info("Transforming raw data...")
        df = transform(raw)

        logger.info("Loading into PostgreSQL...")
        load(df)

        logger.info("Pipeline run complete.")
    except Exception:
        logger.exception("Pipeline run failed")
        raise


if __name__ == "__main__":
    main()
