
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


def check_weather_quality(records):

    issues = []
    seen_timestamps = set()

    fields = [
        "temperature_c",
        "humidity_pct",
        "precipitation_mm",
        "wind_speed_kmh",
        "wind_direction_deg"
    ]

    for index, record in enumerate(records):

        timestamp = record.get("observed_at")

        # Check missing timestamp
        if not timestamp:
            issues.append({
                "record": index,
                "issue_type": "MISSING_TIMESTAMP",
                "details": "Weather record has no timestamp"
            })

        # Check duplicate timestamp
        elif timestamp in seen_timestamps:
            issues.append({
                "record": index,
                "issue_type": "DUPLICATE_TIMESTAMP",
                "details": f"Duplicate timestamp: {timestamp}"
            })

        else:
            seen_timestamps.add(timestamp)

        # Check missing values
        for field in fields:

            if record.get(field) is None:
                issues.append({
                    "record": index,
                    "issue_type": "MISSING_VALUE",
                    "details": f"Missing {field}"
                })

        # Check invalid humidity
        humidity = record.get("humidity_pct")

        if humidity is not None and not 0 <= humidity <= 100:
            issues.append({
                "record": index,
                "issue_type": "INVALID_HUMIDITY",
                "details": "Humidity outside 0-100%"
            })

        # Check negative measurements
        for field in ["precipitation_mm", "wind_speed_kmh"]:

            value = record.get(field)

            if value is not None and value < 0:
                issues.append({
                    "record": index,
                    "issue_type": "NEGATIVE_VALUE",
                    "details": f"Negative value for {field}"
                })

        # Check wind direction
        wind_direction = record.get("wind_direction_deg")

        if wind_direction is not None and not 0 <= wind_direction <= 360:
            issues.append({
                "record": index,
                "issue_type": "INVALID_WIND_DIRECTION",
                "details": "Wind direction outside 0-360 degrees"
            })

    return issues


def check_air_quality(records):

    issues = []
    seen_timestamps = set()

    fields = [
        "pm2_5",
        "pm10",
        "us_aqi",
        "ozone",
        "nitrogen_dioxide"
    ]

    for index, record in enumerate(records):

        timestamp = record.get("observed_at")

        # Check missing timestamp
        if not timestamp:
            issues.append({
                "record": index,
                "issue_type": "MISSING_TIMESTAMP",
                "details": "Air quality record has no timestamp"
            })

        # Check duplicate timestamp
        elif timestamp in seen_timestamps:
            issues.append({
                "record": index,
                "issue_type": "DUPLICATE_TIMESTAMP",
                "details": f"Duplicate timestamp: {timestamp}"
            })

        else:
            seen_timestamps.add(timestamp)

        # Check missing and negative values
        for field in fields:

            value = record.get(field)

            if value is None:
                issues.append({
                    "record": index,
                    "issue_type": "MISSING_VALUE",
                    "details": f"Missing {field}"
                })

            elif value < 0:
                issues.append({
                    "record": index,
                    "issue_type": "NEGATIVE_VALUE",
                    "details": f"Negative value for {field}"
                })

    return issues
