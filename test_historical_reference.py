from extraction.historical_reference_api import fetch_historical_weather

data = fetch_historical_weather(
    latitude=19.03,
    longitude=73.03,
    start_date="2025-01-01",
    end_date="2025-01-07"
)

hourly = data["hourly"]

print("Total reference records:", len(hourly["time"]))

for i in range(5):

    print("\nTimestamp:", hourly["time"][i])
    print("Temperature:", hourly["temperature_2m"][i])
    print("Humidity:", hourly["relative_humidity_2m"][i])