
from transformation.validation import (
    check_weather_quality,
    check_air_quality
)

# Sample weather records
weather_records = [
    {
        "observed_at": "2026-11-19T10:00",
        "temperature_c": 30,
        "humidity_pct": 65,
        "precipitation_mm": 0,
        "wind_speed_kmh": 12,
        "wind_direction_deg": 180
    },
    {
        "observed_at": "2026-11-19T11:00",
        "temperature_c": 31,
        "humidity_pct": 120,
        "precipitation_mm": -2,
        "wind_speed_kmh": 10,
        "wind_direction_deg": 190
    }
]

# Sample air quality records
air_records = [
    {
        "observed_at": "2026-11-19T10:00",
        "pm2_5": 35,
        "pm10": 60,
        "us_aqi": 75,
        "ozone": 40,
        "nitrogen_dioxide": 20
    },
    {
        "observed_at": "2026-11-19T11:00",
        "pm2_5": -5,
        "pm10": 60,
        "us_aqi": 75,
        "ozone": 40,
        "nitrogen_dioxide": 20
    }
]

# Run quality checks
weather_issues = check_weather_quality(weather_records)
air_issues = check_air_quality(air_records)

print("\n========== WEATHER QUALITY ISSUES ==========")

for issue in weather_issues:
    print(issue)

print("\n========== AIR QUALITY ISSUES ==========")

for issue in air_issues:
    print(issue)

print("\n========== TEST COMPLETED ==========")
