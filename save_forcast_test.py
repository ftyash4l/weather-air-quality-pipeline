import os
import requests
import mysql.connector

from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv

load_dotenv()

# 1. Fetch weather forecast

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 19.03,
    "longitude": 73.03,
    "hourly": (
        "temperature_2m,"
        "relative_humidity_2m,"
        "precipitation,"
        "wind_speed_10m,"
        "wind_direction_10m"
    ),
    "forecast_days": 2,
    "timezone": "Asia/Kolkata"
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

hourly = response.json()["hourly"]

# 2. Record forecast issue time

issued_at = datetime.now(
    ZoneInfo("Asia/Kolkata")
).replace(tzinfo=None)

# 3. Connect to MySQL

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = conn.cursor()

# 4. Insert forecast data

sql = """
INSERT IGNORE INTO forecasts
(
    city_id,
    issued_at,
    target_at,
    temperature_c,
    humidity_pct,
    precipitation_mm,
    wind_speed_kmh,
    wind_direction_deg
)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
"""

saved = 0

for i in range(5):

    row = (
        1,
        issued_at,
        hourly["time"][i].replace("T", " "),
        hourly["temperature_2m"][i],
        hourly["relative_humidity_2m"][i],
        hourly["precipitation"][i],
        hourly["wind_speed_10m"][i],
        hourly["wind_direction_10m"][i]
    )

    cursor.execute(sql, row)

    saved += cursor.rowcount

conn.commit()

print("Forecast rows saved:", saved)

cursor.close()
conn.close()