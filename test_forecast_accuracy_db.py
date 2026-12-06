from analysis.forecast_accuracy import evaluate_forecast

# Navi Mumbai
city_id = 1
latitude = 19.03
longitude = 73.03

start_date = "2025-01-01"
end_date = "2025-01-07"

results = evaluate_forecast(
    city_id,
    latitude,
    longitude,
    start_date,
    end_date
)