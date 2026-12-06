def get_aqi_category(aqi):

    if aqi is None:
        return "Unavailable"

    if aqi <= 50:
        return "Good"

    elif aqi <= 100:
        return "Moderate"

    elif aqi <= 150:
        return "Unhealthy for Sensitive Groups"

    elif aqi <= 200:
        return "Unhealthy"

    elif aqi <= 300:
        return "Very Unhealthy"

    else:
        return "Hazardous"


def get_weather_description(code):

    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        80: "Rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        95: "Thunderstorm"
    }

    return weather_codes.get(code, "Unknown weather condition")


def generate_insights(weather, air_quality):

    insights = []

    temperature = weather.get("temperature_2m")
    feels_like = weather.get("apparent_temperature")
    humidity = weather.get("relative_humidity_2m")
    wind = weather.get("wind_speed_10m")
    weather_code = weather.get("weather_code")

    aqi = air_quality.get("us_aqi")
    pm25 = air_quality.get("pm2_5")
    pm10 = air_quality.get("pm10")

    # Temperature insights
    if temperature is not None:

        if temperature >= 35:
            insights.append(
                "High temperature detected. Take precautions against heat."
            )

        elif temperature >= 30:
            insights.append(
                "The weather is warm. Stay hydrated."
            )

        elif temperature <= 15:
            insights.append(
                "The weather is relatively cool."
            )

        else:
            insights.append(
                "Temperature is within a moderate range."
            )

    # Feels-like temperature
    if feels_like is not None and temperature is not None:

        if feels_like - temperature >= 3:
            insights.append(
                "It feels noticeably warmer than the actual temperature."
            )

    # Humidity
    if humidity is not None:

        if humidity >= 80:
            insights.append(
                "High humidity may make the weather feel uncomfortable."
            )

        elif humidity <= 30:
            insights.append(
                "Air humidity is relatively low."
            )

    # Wind
    if wind is not None and wind >= 30:
        insights.append(
            "Strong winds detected."
        )

    # Weather condition
    if weather_code is not None:
        insights.append(
            "Weather condition: " +
            get_weather_description(weather_code)
        )

    # AQI insights
    aqi_category = get_aqi_category(aqi)

    if aqi is not None:

        insights.append(
            f"Air Quality Index is {aqi}: {aqi_category}."
        )

        if aqi > 100:
            insights.append(
                "Sensitive individuals should consider reducing prolonged outdoor exertion."
            )

        elif aqi <= 50:
            insights.append(
                "Air quality is good."
            )

    return {
        "aqi_category": aqi_category,
        "insights": insights,
        "pollutants": {
            "pm2_5": pm25,
            "pm10": pm10
        }
    }