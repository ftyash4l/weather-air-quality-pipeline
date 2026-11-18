import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 19.03,
    "longitude": 73.03,
    "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,wind_direction_10m",
    "forecast_days": 2,
    "timezone": "Asia/Kolkata",
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
data = response.json()

times = data["hourly"]["time"]
temps = data["hourly"]["temperature_2m"]

print("Total hours received:", len(times))
for i in range(5):
    print(times[i], temps[i])