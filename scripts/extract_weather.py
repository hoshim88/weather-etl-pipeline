"""Step 1: get hourly temperatures for Riga from Open-Meteo and save them to a CSV file."""

import csv
import sys
from datetime import datetime, timezone

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"
CSV_FILE = "data/weather.csv"

PARAMS = {
    "latitude": 56.95,
    "longitude": 24.10,
    "hourly": "temperature_2m",
    "past_days": 7,
    "forecast_days": 1,
    "timezone": "UTC",
}


def fetch_weather():
    """Ask the API for the data and return its JSON answer."""
    response = requests.get(API_URL, params=PARAMS, timeout=30)
    response.raise_for_status()  # stop here if the API returned an error
    return response.json()


def get_readings(data):
    """Turn the JSON into a list of (time, temperature) rows."""
    times = data["hourly"]["time"]
    temperatures = data["hourly"]["temperature_2m"]
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M")

    readings = []
    for time, temperature in zip(times, temperatures):
        # The API also returns the rest of today, which is a forecast.
        # Keep only hours that have already passed and have a value.
        if time <= now and temperature is not None:
            readings.append((time, temperature))
    return readings


def save_csv(readings):
    """Write the rows to the CSV file."""
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["time_utc", "temperature_c"])
        writer.writerows(readings)


def main():
    try:
        data = fetch_weather()
    except requests.RequestException as error:
        sys.exit(f"Could not get weather data: {error}")

    readings = get_readings(data)
    save_csv(readings)
    print(f"Saved {len(readings)} readings to {CSV_FILE}")


if __name__ == "__main__":
    main()
