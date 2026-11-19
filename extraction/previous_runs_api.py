
import requests

PREVIOUS_RUNS_URL = "https://previous-runs-api.open-meteo.com/v1/forecast"


def fetch_previous_weather(
    latitude,
    longitude,
    start_date,
    end_date
):

    params = {
        "latitude": latitude,
        "longitude": longitude,

        "hourly": (
            "temperature_2m_previous_day1,"
            "relative_humidity_2m_previous_day1,"
            "precipitation_previous_day1,"
            "wind_speed_10m_previous_day1"
        ),

        "start_date": start_date,
        "end_date": end_date,

        "timezone": "Asia/Kolkata"
    }

    response = requests.get(
        PREVIOUS_RUNS_URL,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    return response.json()
