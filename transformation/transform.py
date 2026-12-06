def transform_weather_data(data):

    hourly = data["hourly"]

    records = []

    for i in range(len(hourly["time"])):

        record = {
            "observed_at": hourly["time"][i],
            "temperature_c": hourly["temperature_2m"][i],
            "humidity_pct": hourly["relative_humidity_2m"][i],
            "precipitation_mm": hourly["precipitation"][i],
            "wind_speed_kmh": hourly["wind_speed_10m"][i],
            "wind_direction_deg": hourly["wind_direction_10m"][i]
        }

        records.append(record)

    return records


def transform_air_quality_data(data):

    hourly = data["hourly"]

    records = []

    for i in range(len(hourly["time"])):

        record = {
            "observed_at": hourly["time"][i],
            "pm2_5": hourly["pm2_5"][i],
            "pm10": hourly["pm10"][i],
            "us_aqi": hourly["us_aqi"][i],
            "ozone": hourly["ozone"][i],
            "nitrogen_dioxide": hourly["nitrogen_dioxide"][i]
        }

        records.append(record)

    return records


def combine_forecast_data(weather_records, air_records):

    air_quality_by_time = {
        record["observed_at"]: record
        for record in air_records
    }

    combined_records = []

    for weather in weather_records:

        timestamp = weather["observed_at"]

        air = air_quality_by_time.get(timestamp)

        if air is None:
            continue

        record = {
            "target_at": timestamp,

            "temperature_c": weather["temperature_c"],
            "humidity_pct": weather["humidity_pct"],
            "precipitation_mm": weather["precipitation_mm"],
            "wind_speed_kmh": weather["wind_speed_kmh"],
            "wind_direction_deg": weather["wind_direction_deg"],

            "pm2_5": air["pm2_5"],
            "pm10": air["pm10"],
            "us_aqi": air["us_aqi"],
            "ozone": air["ozone"],
            "nitrogen_dioxide": air["nitrogen_dioxide"]
        }

        combined_records.append(record)

    return combined_records

def transform_historical_data(data):

    hourly = data["hourly"]

    records = []

    for i in range(len(hourly["time"])):

        record = {
            "observed_at": hourly["time"][i],
            "temperature_c": hourly["temperature_2m"][i],
            "humidity_pct": hourly["relative_humidity_2m"][i],
            "precipitation_mm": hourly["precipitation"][i],
            "wind_speed_kmh": hourly["wind_speed_10m"][i]
        }

        records.append(record)

    return records