from backend.database import get_db_connection


def get_forecast_accuracy(city_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT
            evaluation_start,
            evaluation_end,
            parameter_name,
            matched_records,
            mae,
            rmse,
            reference_source,
            evaluated_at
        FROM forecast_accuracy
        WHERE city_id = %s
        ORDER BY evaluated_at DESC
    """

    cursor.execute(query, (city_id,))
    results = cursor.fetchall()

    cursor.close()
    conn.close()

    # Convert Decimal values into JSON-compatible floats
    for record in results:
        if record["mae"] is not None:
            record["mae"] = float(record["mae"])

        if record["rmse"] is not None:
            record["rmse"] = float(record["rmse"])

    return results