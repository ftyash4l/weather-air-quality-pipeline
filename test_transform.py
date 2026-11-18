from extraction.weather_api import fetch_weather
from extraction.air_quality_api import fetch_air_quality

from transformation.transform import (
    transform_weather_data,
    transform_air_quality_data
)

latitude = 19.03
longitude = 73.03

weather = fetch_weather(latitude, longitude)
air_quality = fetch_air_quality(latitude, longitude)

weather_records = transform_weather_data(weather)
air_records = transform_air_quality_data(air_quality)

print("Weather records:", len(weather_records))
print("Air quality records:", len(air_records))

print("\nFirst weather record:")
print(weather_records[0])

print("\nFirst air quality record:")
print(air_records[0])