from extraction.previous_runs_api import fetch_previous_weather
from extraction.historical_reference_api import fetch_historical_weather

# Navi Mumbai coordinates
latitude = 19.03
longitude = 73.03

start_date = "2025-01-01"
end_date = "2025-01-07"

# Fetch archived forecasts
forecast = fetch_previous_weather(
    latitude, longitude, start_date, end_date
)

# Fetch ERA5 reference data
reference = fetch_historical_weather(
    latitude, longitude, start_date, end_date
)

forecast_hourly = forecast["hourly"]
reference_hourly = reference["hourly"]

# Match timestamps
reference_data = dict(zip(
    reference_hourly["time"],
    reference_hourly["temperature_2m"]
))

errors = []

for timestamp, predicted in zip(
    forecast_hourly["time"],
    forecast_hourly["temperature_2m_previous_day1"]
):

    actual = reference_data.get(timestamp)

    if predicted is not None and actual is not None:
        errors.append(predicted - actual)

if not errors:
    raise ValueError("No matching temperature records found")

# Calculate MAE and RMSE
mae = sum(abs(error) for error in errors) / len(errors)

rmse = (
    sum(error ** 2 for error in errors) / len(errors)
) ** 0.5

print("\n========== FORECAST ACCURACY ==========")
print("Matched records:", len(errors))
print("Temperature MAE:", round(mae, 3), "°C")
print("Temperature RMSE:", round(rmse, 3), "°C")