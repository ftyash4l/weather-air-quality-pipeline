import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def save_accuracy_results(results, city_id, start_date, end_date):

    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    cursor = conn.cursor()

    query = """
        INSERT INTO forecast_accuracy
        (city_id, evaluation_start, evaluation_end,
         parameter_name, matched_records, mae, rmse)
        VALUES (%s, %s, %s, %s, %s, %s, %s)

        ON DUPLICATE KEY UPDATE
            matched_records = VALUES(matched_records),
            mae = VALUES(mae),
            rmse = VALUES(rmse),
            evaluated_at = CURRENT_TIMESTAMP
    """

    values = []

    for result in results:
        values.append((
            city_id,
            start_date,
            end_date,
            result["parameter"],
            result["matched_records"],
            result["mae"],
            result["rmse"]
        ))

    cursor.executemany(query, values)

    conn.commit()
    saved = cursor.rowcount

    cursor.close()
    conn.close()

    return saved