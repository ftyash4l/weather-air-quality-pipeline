import mysql.connector
import os
import math
from datetime import datetime
from dotenv import load_dotenv

from extraction.previous_runs_api import fetch_previous_weather
from loading.accuracy_storage import save_accuracy_results

load_dotenv()


def get_reference_data(city_id, start_date, end_date):

    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT observed_at, temperature_c, humidity_pct,
               precipitation_mm, wind_speed_kmh
        FROM historical_reference
        WHERE city_id = %s
        AND DATE(observed_at) BETWEEN %s AND %s
    """

    cursor.execute(query, (city_id, start_date, end_date))

    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return records


def calculate_metrics(predictions, actuals):

    errors = [
        prediction - actual
        for prediction, actual in zip(predictions, actuals)
    ]

    mae = sum(abs(error) for error in errors) / len(errors)

    rmse = math.sqrt(
        sum(error ** 2 for error in errors) / len(errors)
    )

    return round(mae, 4), round(rmse, 4)

def normalize_timestamp(value):

    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M:%S")

    parsed = datetime.fromisoformat(value)

    return parsed.strftime("%Y-%m-%d %H:%M:%S")

def evaluate_forecast(city_id, latitude, longitude,
                      start_date, end_date):

    print("\nFetching previous forecast data...")

    forecast_data = fetch_previous_weather(
        latitude, longitude, start_date, end_date
    )

    forecast_hourly = forecast_data["hourly"]

    print("Reading ERA5 reference data from MySQL...")

    reference_records = get_reference_data(
        city_id, start_date, end_date
    )

    reference_map = {
    normalize_timestamp(record["observed_at"]): record
    for record in reference_records
}

    parameters = {
        "Temperature": (
            "temperature_2m_previous_day1",
            "temperature_c"
        ),
        "Humidity": (
            "relative_humidity_2m_previous_day1",
            "humidity_pct"
        ),
        "Precipitation": (
            "precipitation_previous_day1",
            "precipitation_mm"
        ),
        "Wind Speed": (
            "wind_speed_10m_previous_day1",
            "wind_speed_kmh"
        )
    }

    results = []

    for name, (forecast_key, reference_key) in parameters.items():

        predictions = []
        actuals = []

        for i, timestamp in enumerate(forecast_hourly["time"]):

            normalized_time = normalize_timestamp(timestamp)

            reference = reference_map.get(normalized_time)

            if reference is None:
                continue

            predicted = forecast_hourly[forecast_key][i]
            actual = reference[reference_key]

            if predicted is None or actual is None:
                continue

            predictions.append(float(predicted))
            actuals.append(float(actual))

        if not predictions:
            print(f"\n{name}: No matching records.")
            continue

        mae, rmse = calculate_metrics(predictions, actuals)

        result = {
            "parameter": name,
            "matched_records": len(predictions),
            "mae": mae,
            "rmse": rmse
        }

        results.append(result)

        print(f"\n{name}")
        print("-------------------------")
        print("Matched records:", len(predictions))
        print("MAE:", mae)
        print("RMSE:", rmse)

    if results:

        print("\nSaving evaluation results to MySQL...")

        save_accuracy_results(
            results,
            city_id,
            start_date,
            end_date
        )

        print("Evaluation results saved successfully!")

    else:
        print("\nNo evaluation results available to save.")

    return results