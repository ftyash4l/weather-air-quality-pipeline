import os
import json
import mysql.connector

from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv

load_dotenv()

IST = ZoneInfo("Asia/Kolkata")


def get_connection():

    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


def save_raw_response(city_id, source, payload, location_id=None):

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO raw_responses
    (city_id, location_id, source, fetched_at, payload)
    VALUES (%s, %s, %s, %s, %s)
    """

    fetched_at = datetime.now(IST).replace(tzinfo=None)

    try:

        cursor.execute(
            sql,
            (
                city_id,
                location_id,
                source,
                fetched_at,
                json.dumps(payload)
            )
        )

        conn.commit()

        print(f"{source} raw response saved successfully!")

    except Exception:

        conn.rollback()
        raise

    finally:

        cursor.close()
        conn.close()