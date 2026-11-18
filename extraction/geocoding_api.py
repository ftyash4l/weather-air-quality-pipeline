import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"


def search_location(location_name):

    params = {
        "name": location_name,
        "count": 10,
        "language": "en",
        "format": "json",
        "countryCode": "IN"
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    return data.get("results", [])