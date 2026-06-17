import requests
import csv

url = "https://api.open-meteo.com/v1/forecast?latitude=56.95&longitude=24.10&current=temperature_2m"

response = requests.get(url)

data = response.json()

temperature = data["current"]["temperature_2m"]
time = data["current"]["time"]

with open("data/weather.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["time", "temperature"])
    writer.writerow([time, temperature])

print("Weather saved successfully!")