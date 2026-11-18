from extraction.weather_api import fetch_weather
from extraction.air_quality_api import fetch_air_quality

from transformation.validation import (
    validate_weather_data,
    validate_air_quality_data
)

latitude = 19.03
longitude = 73.03

weather = fetch_weather(latitude, longitude)
air_quality = fetch_air_quality(latitude, longitude)

weather_errors = validate_weather_data(weather)
air_errors = validate_air_quality_data(air_quality)

print("WEATHER VALIDATION")

if weather_errors:
    print(weather_errors)
else:
    print("Weather data is valid!")

print("\nAIR QUALITY VALIDATION")

if air_errors:
    print(air_errors)
else:
    print("Air quality data is valid!")