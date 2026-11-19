from extraction.previous_runs_api import fetch_previous_weather

data = fetch_previous_weather(
    latitude=19.03,
    longitude=73.03,
    start_date="2025-01-01",
    end_date="2025-01-07"
)

hourly = data["hourly"]

print("Total timestamps:", len(hourly["time"]))

for i in range(5):

    print("\nTimestamp:", hourly["time"][i])

    print(
        "Temperature:",
        hourly["temperature_2m_previous_day1"][i]
    )

    print(
        "Humidity:",
        hourly["relative_humidity_2m_previous_day1"][i]
    )