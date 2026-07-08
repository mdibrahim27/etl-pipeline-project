# Weather ETL Pipeline

A daily batch ETL pipeline that pulls hourly weather forecast data from the free
[Open-Meteo API](https://open-meteo.com/) (no API key required), cleans it with Pandas,
and loads it into PostgreSQL. Orchestrated with Apache Airflow for automatic daily runs.

## Architecture

```
Open-Meteo API --> extract.py --> transform.py --> load.py --> PostgreSQL
                                        ^
                                        |
                                  Airflow DAG (daily)
```

## Tech stack

- Python (requests, pandas, SQLAlchemy)
- PostgreSQL (via Docker)
- Apache Airflow (scheduling)

## Setup

1. **Clone and install dependencies**

   ```bash
   git clone https://github.com/yourusername/etl-pipeline-project.git
   cd etl-pipeline-project
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Start PostgreSQL**

   ```bash
   docker compose up -d
   ```

3. **Configure environment variables**

   ```bash
   cp .env.example .env
   # edit .env if you changed the Postgres password/db name
   ```

4. **Run the pipeline manually**

   ```bash
   python main.py
   ```

5. **Verify the data landed**

   ```bash
   docker exec -it pg-etl psql -U postgres -d etl_db -c "SELECT * FROM weather_hourly LIMIT 5;"
   ```

## Scheduling with Airflow

Copy `dags/etl_dag.py` (and `extract.py`, `transform.py`, `load.py`) into your Airflow
`dags/` folder, then:

```bash
airflow db init
airflow webserver --port 8080 &
airflow scheduler &
```

Open `http://localhost:8080`, find `daily_weather_etl_pipeline`, and trigger it manually
to test, or let it run on its `@daily` schedule.

## Project structure

```
etl-pipeline-project/
├── extract.py          # pulls raw JSON from Open-Meteo
├── transform.py         # cleans raw JSON into a tidy DataFrame
├── load.py               # writes the DataFrame into PostgreSQL
├── main.py                # runs extract -> transform -> load
├── dags/
│   └── etl_dag.py          # Airflow DAG for daily scheduling
├── docker-compose.yml        # local PostgreSQL
├── requirements.txt
├── .env.example
└── .gitignore
```

## What I learned

- Structuring an ETL pipeline into independent, testable extract/transform/load functions
- Writing idempotent-friendly loads with Pandas' `to_sql`
- Scheduling recurring jobs with Airflow DAGs and PythonOperator
- Keeping secrets out of source control with `.env` + `.gitignore`

## Next steps

- Switch `load()` to an upsert pattern keyed on `forecast_time` to avoid duplicate rows
  on overlapping runs
- Add a small Streamlit dashboard to visualize the stored forecast history
- Add Airflow failure alerts (email/Slack) via `on_failure_callback`
