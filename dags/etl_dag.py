"""
dags/etl_dag.py
Schedules the weather ETL pipeline to run automatically once a day.

Copy this file into your Airflow DAGs folder (usually ~/airflow/dags/),
and make sure extract.py, transform.py, and load.py are importable
(e.g. also copied into the dags folder, or added to PYTHONPATH).
"""

from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator

from extract import extract
from transform import transform
from load import load


def run_pipeline() -> None:
    load(transform(extract()))


with DAG(
    dag_id="daily_weather_etl_pipeline",
    description="Extract weather data from Open-Meteo, transform, and load into PostgreSQL",
    schedule="@daily",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    tags=["etl", "weather", "portfolio"],
) as dag:
    run_task = PythonOperator(
        task_id="run_etl",
        python_callable=run_pipeline,
    )
