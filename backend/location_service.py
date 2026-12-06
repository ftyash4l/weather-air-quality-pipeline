import requests

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

AIR_QUALITY_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"


def fetch_location_weather(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "apparent_temperature,"
            "precipitation,"
            "weather_code,"
            "cloud_cover,"
            "wind_speed_10m,"
            "wind_direction_10m"
        ),
        "timezone": "auto"
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    return response.json()


def fetch_location_air_quality(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "pm2_5,"
            "pm10,"
            "us_aqi,"
            "ozone,"
            "nitrogen_dioxide"
        ),
        "timezone": "auto"
    }

    response = requests.get(
        AIR_QUALITY_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    return response.json()

def fetch_location_weather_forecast(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation_probability,"
            "precipitation,"
            "wind_speed_10m,"
            "weather_code"
        ),
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_sum,"
            "precipitation_probability_max,"
            "wind_speed_10m_max,"
            "weather_code"
        ),
        "forecast_days": 7,
        "timezone": "auto"
    }

    response = requests.get(
        WEATHER_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    return response.json()


def fetch_location_air_forecast(latitude, longitude):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": (
            "pm2_5,"
            "pm10,"
            "us_aqi"
        ),
        "forecast_days": 2,
        "timezone": "auto"
    }

    response = requests.get(
        AIR_QUALITY_URL,
        params=params,
        timeout=20
    )

    response.raise_for_status()
    return response.json()

import requests

NOMINATIM_URL = "https://nominatim.openstreetmap.org/reverse"


def get_location_name(latitude, longitude):

    params = {
        "lat": latitude,
        "lon": longitude,
        "format": "jsonv2",
        "zoom": 14,
        "addressdetails": 1
    }

    headers = {
        "User-Agent": "WeatherIQ-Student-Project/1.0"
    }

    response = requests.get(
        NOMINATIM_URL,
        params=params,
        headers=headers,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    address = data.get("address", {})

    locality = (
        address.get("suburb")
        or address.get("neighbourhood")
        or address.get("village")
        or address.get("town")
        or address.get("city")
        or address.get("county")
        or "Unknown location"
    )

    return {
        "name": locality,
        "city": address.get("city") or address.get("town") or "",
        "state": address.get("state", ""),
        "country": address.get("country", ""),
        "display_name": data.get("display_name", "")
    }