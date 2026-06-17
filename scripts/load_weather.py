import requests
import psycopg2

url = "https://api.open-meteo.com/v1/forecast?latitude=56.95&longitude=24.10&current=temperature_2m"

response = requests.get(url)
data = response.json()

time = data["current"]["time"]
temperature = data["current"]["temperature_2m"]

conn = psycopg2.connect(
    dbname="weather_db",
    user="hoshimbekmurodov"
)

cursor = conn.cursor()

cursor.execute(
    """
    INSERT INTO weather_data (time, temperature)
    VALUES (%s, %s)
    """,
    (time, temperature)
)

conn.commit()

print("Weather data loaded into PostgreSQL successfully!")

cursor.close()
conn.close()