import mysql.connector
import os
from dotenv import load_dotenv

from extraction.historical_reference_api import fetch_historical_weather
from transformation.transform import transform_historical_data
from loading.historical_reference_storage import save_historical_reference

from analysis.forecast_accuracy import evaluate_forecast

load_dotenv()

START_DATE = "2025-01-01"
END_DATE = "2025-01-07"


def get_cities():

    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT id, name, latitude, longitude
        FROM cities
    """)

    cities = cursor.fetchall()

    cursor.close()
    conn.close()

    return cities


def main():

    cities = get_cities()

    for city in cities:

        print("\n" + "=" * 45)
        print("Processing:", city["name"])
        print("=" * 45)

        try:

            print("Fetching ERA5 reference data...")

            historical_data = fetch_historical_weather(
                city["latitude"],
                city["longitude"],
                START_DATE,
                END_DATE
            )

            records = transform_historical_data(historical_data)

            print("Historical records:", len(records))

            print("Saving historical data...")

            save_historical_reference(
                records,
                city["id"]
            )

            print("Evaluating forecast...")

            evaluate_forecast(
                city["id"],
                city["latitude"],
                city["longitude"],
                START_DATE,
                END_DATE
            )

        except Exception as error:

            print("Error processing", city["name"], ":", error)

    print("\nAll city evaluations completed.")


if __name__ == "__main__":
    main()