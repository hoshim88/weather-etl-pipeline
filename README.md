# Weather ETL Pipeline

## Project Overview

This project demonstrates a simple ETL pipeline using Python and PostgreSQL.

The pipeline:

1. Extracts real-time weather data from the Open-Meteo API
2. Transforms JSON responses into structured data
3. Saves weather information into CSV files
4. Loads weather records into PostgreSQL

## Technologies

- Python
- Requests
- PostgreSQL
- psycopg2
- CSV

## Project Structure

weather-etl-pipeline/

├── data/

├── scripts/

│ ├── extract_weather.py

│ └── load_weather.py

├── sql/

├── requirements.txt

└── README.md

## Example Workflow

Open-Meteo API

↓

Python

↓

CSV

↓

PostgreSQL

## Skills Demonstrated

- REST API integration
- JSON parsing
- CSV processing
- PostgreSQL database operations
- ETL pipeline development