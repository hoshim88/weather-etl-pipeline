# Riga Weather Data Pipeline

A small data pipeline in Python and PostgreSQL. It collects hourly temperatures for Riga, saves them to a CSV file and loads them into a database, where they can be analysed with SQL.

```
Open-Meteo API  →  extract_weather.py  →  data/weather.csv  →  load_weather.py  →  PostgreSQL
```

## What it does

1. **Extract:** asks the free [Open-Meteo API](https://open-meteo.com/) for the last 7 days of hourly temperatures. No API key is needed.
2. **Transform:** turns the JSON answer into simple rows, and removes empty values and hours that are still a forecast.
3. **Load:** inserts the rows into PostgreSQL with parameterized SQL. Hours that are already saved are skipped, so it is safe to run again.

## How to run it

You need Python 3 and PostgreSQL installed and running. Run these commands in a terminal on macOS or Linux.

**1. Download the project and install the Python packages**

```bash
git clone https://github.com/hoshim88/weather-etl-pipeline.git
cd weather-etl-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**2. Create the database and the table**

```bash
createdb weather_db
psql -d weather_db -f sql/create_tables.sql
```

If `weather_db` already exists, skip the first command.

**3. Run the pipeline**

```bash
python scripts/extract_weather.py
python scripts/load_weather.py
```

**4. See the result:** the lowest, average and highest temperature for each day

```bash
psql -d weather_db -f sql/daily_summary.sql
```

The database connection uses your computer username by default. If your PostgreSQL needs a different user or a password, set them first:

```bash
export PGUSER=your_user
export PGPASSWORD=your_password
```

## Project structure

| File | Purpose |
|---|---|
| `scripts/extract_weather.py` | Gets the data from the API and writes the CSV |
| `scripts/load_weather.py` | Reads the CSV and loads it into PostgreSQL |
| `sql/create_tables.sql` | Creates the `weather_readings` table |
| `sql/daily_summary.sql` | Example query: daily minimum, average and maximum |
| `data/weather.csv` | Output of the latest run |
| `requirements.txt` | Python packages the project needs |

## Good to know

- All times are in UTC.
- Open-Meteo temperatures come from weather models for the chosen location, not from one physical weather station.
