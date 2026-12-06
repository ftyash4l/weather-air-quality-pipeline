from extraction.previous_runs_api import fetch_previous_weather
from extraction.historical_reference_api import fetch_historical_weather

# Navi Mumbai coordinates
latitude = 19.03
longitude = 73.03

start_date = "2025-01-01"
end_date = "2025-01-07"

# Fetch forecast data
forecast = fetch_previous_weather(
    latitude, longitude, start_date, end_date
)

# Fetch ERA5 reference data
reference = fetch_historical_weather(
    latitude, longitude, start_date, end_date
)

forecast_hourly = forecast["hourly"]
reference_hourly = reference["hourly"]

print("\nPRECIPITATION CHECK")

forecast_rain = forecast_hourly["precipitation_previous_day1"]
actual_rain = reference_hourly["precipitation"]

print("Forecast non-zero values:",
      sum(1 for x in forecast_rain if x is not None and x > 0))

print("Reference non-zero values:",
      sum(1 for x in actual_rain if x is not None and x > 0))

print("Forecast sample:", forecast_rain[:10])
print("Reference sample:", actual_rain[:10])

# Match timestamps
reference_data = {
    timestamp: i
    for i, timestamp in enumerate(reference_hourly["time"])
}

# Variables to evaluate
parameters = {
    "Temperature": (
        "temperature_2m_previous_day1",
        "temperature_2m",
        "°C"
    ),
    "Humidity": (
        "relative_humidity_2m_previous_day1",
        "relative_humidity_2m",
        "%"
    ),
    "Precipitation": (
        "precipitation_previous_day1",
        "precipitation",
        "mm"
    ),
    "Wind Speed": (
        "wind_speed_10m_previous_day1",
        "wind_speed_10m",
        "km/h"
    )
}

print("\n========== FORECAST RELIABILITY ==========")

for name, (forecast_key, reference_key, unit) in parameters.items():

    errors = []

    for i, timestamp in enumerate(forecast_hourly["time"]):

        if timestamp not in reference_data:
            continue

        j = reference_data[timestamp]

        predicted = forecast_hourly[forecast_key][i]
        actual = reference_hourly[reference_key][j]

        if predicted is not None and actual is not None:

            errors.append(predicted - actual)

    if not errors:
        print(f"\n{name}: No matching records")
        continue

    # Calculate MAE
    mae = sum(abs(error) for error in errors) / len(errors)

    # Calculate RMSE
    rmse = (
        sum(error ** 2 for error in errors) / len(errors)
    ) ** 0.5

    print(f"\n{name}")
    print("Matched records:", len(errors))
    print("MAE:", round(mae, 3), unit)
    print("RMSE:", round(rmse, 3), unit)