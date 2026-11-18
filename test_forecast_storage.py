from extraction.weather_api import fetch_weather
from extraction.air_quality_api import fetch_air_quality

from transformation.transform import (
    transform_weather_data,
    transform_air_quality_data,
    combine_forecast_data
)

from loading.forecast_storage import save_forecasts

latitude = 19.03
longitude = 73.03

city_id = 1
location_id = 1

weather = fetch_weather(latitude, longitude)
air = fetch_air_quality(latitude, longitude)

weather_records = transform_weather_data(weather)
air_records = transform_air_quality_data(air)

combined = combine_forecast_data(
    weather_records,
    air_records
)

save_forecasts(city_id, location_id, combined)