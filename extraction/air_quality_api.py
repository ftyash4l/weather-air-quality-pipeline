import requests

AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"


def fetch_air_quality(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,

        "hourly": (
            "pm2_5,"
            "pm10,"
            "us_aqi,"
            "ozone,"
            "nitrogen_dioxide"
        ),

        "forecast_days": 2,
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(
        AIR_QUALITY_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    return response.json()