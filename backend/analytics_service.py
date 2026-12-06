
from backend.database import get_db_connection


def get_historical_readings(city_id, limit=168):
    """
    Fetch historical weather observations from ERA5 reference data.
    """

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            observed_at,
            temperature_c,
            humidity_pct,
            precipitation_mm,
            wind_speed_kmh
        FROM historical_reference
        WHERE city_id = %s
        ORDER BY observed_at DESC
        LIMIT %s
    """

    cursor.execute(query, (city_id, limit))
    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return records


def get_air_quality_forecast_history(city_id, limit=168):
    """
    Fetch stored air-quality forecast records.
    These are forecast values, not historical observations.
    """

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            issued_at,
            target_at,
            us_aqi,
            pm2_5,
            pm10
        FROM forecasts
        WHERE city_id = %s
        ORDER BY target_at DESC
        LIMIT %s
    """

    cursor.execute(query, (city_id, limit))
    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return records


def get_city_air_quality_comparison():
    """
    Compare the latest stored air-quality forecast
    across configured cities.
    """

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            c.id AS city_id,
            c.name AS city_name,
            f.us_aqi,
            f.pm2_5,
            f.pm10,
            f.target_at
        FROM cities c
        JOIN forecasts f ON c.id = f.city_id
        JOIN (
            SELECT city_id, MAX(target_at) AS latest_target
            FROM forecasts
            WHERE us_aqi IS NOT NULL
            GROUP BY city_id
        ) latest
        ON f.city_id = latest.city_id
        AND f.target_at = latest.latest_target
        ORDER BY f.us_aqi DESC
    """

    cursor.execute(query)
    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return records
