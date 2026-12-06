import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def save_historical_reference(records, city_id, location_id=None):

    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    cursor = conn.cursor()

    query = """
        INSERT INTO historical_reference
        (
            city_id, location_id, observed_at,
            temperature_c, humidity_pct,
            precipitation_mm, wind_speed_kmh
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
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
            record["observed_at"],
            record["temperature_c"],
            record["humidity_pct"],
            record["precipitation_mm"],
            record["wind_speed_kmh"]
        ))

    cursor.executemany(query, values)
    conn.commit()

    saved = cursor.rowcount

    cursor.close()
    conn.close()

    return saved