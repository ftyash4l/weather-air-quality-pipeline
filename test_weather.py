from extraction.weather_api import fetch_weather

# Navi Mumbai coordinates
data = fetch_weather(19.03, 73.03)

print("Weather API connected successfully!")

print("\nHOURLY WEATHER")

hourly = data["hourly"]

for i in range(5):

    print(
        hourly["time"][i],
        "Temperature:", hourly["temperature_2m"][i],
        "Humidity:", hourly["relative_humidity_2m"][i],
        "Wind:", hourly["wind_speed_10m"][i]
    )


print("\nDAILY FORECAST")

daily = data["daily"]

for i in range(len(daily["time"])):

    print(
        daily["time"][i],
        "Max:", daily["temperature_2m_max"][i],
        "Min:", daily["temperature_2m_min"][i]
    )