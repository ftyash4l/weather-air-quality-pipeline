from extraction.air_quality_api import fetch_air_quality

# Navi Mumbai coordinates
data = fetch_air_quality(19.03, 73.03)

print("Air Quality API connected successfully!")

hourly = data["hourly"]

print("\nAIR QUALITY DATA\n")

for i in range(5):

    print(
        hourly["time"][i],
        "PM2.5:", hourly["pm2_5"][i],
        "PM10:", hourly["pm10"][i],
        "US AQI:", hourly["us_aqi"][i],
        "Ozone:", hourly["ozone"][i],
        "NO2:", hourly["nitrogen_dioxide"][i]
    )