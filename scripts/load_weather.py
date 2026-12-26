"""Step 2: read the CSV file and load the temperatures into PostgreSQL."""

import csv
import os
import sys

import psycopg2

CSV_FILE = "data/weather.csv"
DB_NAME = os.getenv("PGDATABASE", "weather_db")

# %s are placeholders: psycopg2 fills in the values safely.
# ON CONFLICT DO NOTHING skips hours that are already in the table.
INSERT_SQL = """
    INSERT INTO weather_readings (time_utc, temperature_c)
    VALUES (%s, %s)
    ON CONFLICT (time_utc) DO NOTHING
"""


def read_csv():
    """Return the CSV rows as a list of (time, temperature)."""
    with open(CSV_FILE, newline="") as file:
        return [(row["time_utc"], row["temperature_c"]) for row in csv.DictReader(file)]


def load_readings(readings):
    """Insert the rows and return how many were new."""
    # The user and password are not in the code. PostgreSQL uses your computer
    # username, or the PGUSER and PGPASSWORD environment variables if they are set.
    conn = psycopg2.connect(dbname=DB_NAME)
    try:
        cursor = conn.cursor()
        new_rows = 0
        for reading in readings:
            cursor.execute(INSERT_SQL, reading)
            new_rows += cursor.rowcount  # 1 if inserted, 0 if skipped
        conn.commit()  # save everything together
        return new_rows
    finally:
        conn.close()


def main():
    try:
        readings = read_csv()
        new_rows = load_readings(readings)
    except FileNotFoundError:
        sys.exit(f"{CSV_FILE} not found. Run scripts/extract_weather.py first.")
    except psycopg2.Error as error:
        sys.exit(f"Database error: {error}")

    print(f"Loaded {new_rows} new readings, skipped {len(readings) - new_rows} already saved")


if __name__ == "__main__":
    main()
