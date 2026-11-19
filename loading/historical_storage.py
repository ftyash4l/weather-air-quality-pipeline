
import os
import mysql.connector

from dotenv import load_dotenv

load_dotenv()


def get_connection():

    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


def save_historical_forecasts(
    city_id,
    location_id,
    records,
    lead_days=1
):

    if not records:
        return 0

    conn = get_connection()
    cursor = conn.cursor()

    try:

        sql = """
            INSERT INTO historical_forecasts (
                city_id,
                location_id,
                forecast_date,
                lead_days,
                temperature_c,
                humidity_pct,
                precipitation_mm,
                wind_speed_kmh
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)

            ON DUPLICATE KEY UPDATE
                temperature_c = VALUES(temperature_c),
                humidity_pct = VALUES(humidity_pct),
                precipitation_mm = VALUES(precipitation_mm),
                wind_speed_kmh = VALUES(wind_speed_kmh)
        """

        values = []

        for record in records:

            values.append((
                city_id,
                location_id,
                record["forecast_date"],
                lead_days,
                record["temperature_c"],
                record["humidity_pct"],
                record["precipitation_mm"],
                record["wind_speed_kmh"]
            ))

        cursor.executemany(sql, values)

        conn.commit()

        return len(values)

    finally:
        cursor.close()
        conn.close()
