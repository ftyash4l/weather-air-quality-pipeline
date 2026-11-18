def validate_weather_data(data):
    errors = []

    if not isinstance(data, dict):
        return ["Invalid weather response format"]

    if "hourly" not in data:
        errors.append("Hourly weather data missing")
        return errors

    hourly = data["hourly"]

    required_fields = [
        "time",
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "wind_speed_10m",
        "wind_direction_10m"
    ]

    for field in required_fields:
        if field not in hourly:
            errors.append(f"Missing field: {field}")

    if not errors:
        lengths = [len(hourly[field]) for field in required_fields]

        if len(set(lengths)) != 1:
            errors.append("Weather data arrays have different lengths")

    return errors


def validate_air_quality_data(data):
    errors = []

    if not isinstance(data, dict):
        return ["Invalid air quality response format"]

    if "hourly" not in data:
        errors.append("Hourly air quality data missing")
        return errors

    hourly = data["hourly"]

    required_fields = [
        "time",
        "pm2_5",
        "pm10",
        "us_aqi",
        "ozone",
        "nitrogen_dioxide"
    ]

    for field in required_fields:
        if field not in hourly:
            errors.append(f"Missing field: {field}")

    if not errors:
        lengths = [len(hourly[field]) for field in required_fields]

        if len(set(lengths)) != 1:
            errors.append("Air quality data arrays have different lengths")

    return errors