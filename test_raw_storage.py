from extraction.weather_api import fetch_weather
from extraction.air_quality_api import fetch_air_quality

from loading.raw_storage import save_raw_response


# Navi Mumbai coordinates

latitude = 19.03
longitude = 73.03

city_id = 1

print("Fetching weather data...")

weather = fetch_weather(latitude, longitude)

save_raw_response(
    city_id,
    "weather",
    weather
)


print("\nFetching air quality data...")

air_quality = fetch_air_quality(latitude, longitude)

save_raw_response(
    city_id,
    "air_quality",
    air_quality
)


print("\nRaw data extraction and storage completed!")