
import csv
import io

from flask import Response
from backend.database import get_db_connection


def export_weather_csv(city_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            observed_at,
            temperature_c,
            humidity_pct,
            precipitation_mm,
            wind_speed_kmh
        FROM historical_reference
        WHERE city_id = %s
        ORDER BY observed_at ASC
    """

    cursor.execute(query, (city_id,))
    records = cursor.fetchall()

    cursor.close()
    connection.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Observed At",
        "Temperature (C)",
        "Humidity (%)",
        "Precipitation (mm)",
        "Wind Speed (km/h)"
    ])

    for row in records:
        writer.writerow([
            row["observed_at"],
            row["temperature_c"],
            row["humidity_pct"],
            row["precipitation_mm"],
            row["wind_speed_kmh"]
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                f"attachment; filename=weather_city_{city_id}.csv"
        }
    )


def export_air_quality_csv(city_id):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT
            issued_at,
            target_at,
            us_aqi,
            pm2_5,
            pm10
        FROM forecasts
        WHERE city_id = %s
        ORDER BY target_at ASC
    """

    cursor.execute(query, (city_id,))
    records = cursor.fetchall()

    cursor.close()
    connection.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Forecast Issued At",
        "Target Time",
        "US AQI",
        "PM2.5",
        "PM10"
    ])

    for row in records:
        writer.writerow([
            row["issued_at"],
            row["target_at"],
            row["us_aqi"],
            row["pm2_5"],
            row["pm10"]
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                f"attachment; filename=air_quality_city_{city_id}.csv"
        }
    )
