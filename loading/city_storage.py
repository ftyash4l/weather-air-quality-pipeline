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


def get_all_cities():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        sql = """
            SELECT
                id,
                name,
                latitude,
                longitude,
                location_id
            FROM cities
        """

        cursor.execute(sql)

        cities = cursor.fetchall()

        return cities

    finally:
        cursor.close()
        conn.close()