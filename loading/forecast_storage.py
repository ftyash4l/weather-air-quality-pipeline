import os
import mysql.connector

from dotenv import load_dotenv
from datetime import datetime

load_dotenv()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


def save_forecasts(city_id, location_id, records):

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        INSERT INTO forecasts (
            city_id,
            location_id,
            issued_at,
            target_at,
            temperature_c,
            humidity_pct,
            precipitation_mm,
            wind_speed_kmh,
            wind_direction_deg,
            pm2_5,
            pm10,
            us_aqi,
            ozone,
            nitrogen_dioxide
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            temperature_c = VALUES(temperature_c),
            humidity_pct = VALUES(humidity_pct),
            precipitation_mm = VALUES(precipitation_mm),
            wind_speed_kmh = VALUES(wind_speed_kmh),
            wind_direction_deg = VALUES(wind_direction_deg),
            pm2_5 = VALUES(pm2_5),
            pm10 = VALUES(pm10),
            us_aqi = VALUES(us_aqi),
            ozone = VALUES(ozone),
            nitrogen_dioxide = VALUES(nitrogen_dioxide)
    """

    issued_at = datetime.now().replace(second=0, microsecond=0)

    try:
        values = []

        for record in records:
            values.append((
                city_id,
                location_id,
                issued_at,
                datetime.fromisoformat(record["target_at"]),
                record["temperature_c"],
                record["humidity_pct"],
                record["precipitation_mm"],
                record["wind_speed_kmh"],
                record["wind_direction_deg"],
                record["pm2_5"],
                record["pm10"],
                record["us_aqi"],
                record["ozone"],
                record["nitrogen_dioxide"]
            ))

        cursor.executemany(sql, values)
        conn.commit()

        print("Forecast records saved:", cursor.rowcount)

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()