
import requests

HISTORICAL_URL = "https://archive-api.open-meteo.com/v1/archive"


def fetch_historical_weather(latitude, longitude, start_date, end_date):

    params = {
        "latitude": latitude,
        "longitude": longitude,

        "start_date": start_date,
        "end_date": end_date,

        "hourly": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation,"
            "wind_speed_10m"
        ),

        "timezone": "Asia/Kolkata",

        "models": "era5"
    }

    response = requests.get(
        HISTORICAL_URL,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    return response.json()
