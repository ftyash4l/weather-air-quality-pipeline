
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


def save_quality_issues(
    issues,
    pipeline_run_id,
    city_id,
    location_id,
    source,
    table_name
):

    if not issues:
        return 0

    conn = get_connection()
    cursor = conn.cursor()

    try:

        sql = """
            INSERT INTO data_quality_logs (
                pipeline_run_id,
                city_id,
                location_id,
                source,
                table_name,
                record_identifier,
                issue_type,
                severity,
                issue_details
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = []

        for issue in issues:

            values.append((
                pipeline_run_id,
                city_id,
                location_id,
                source,
                table_name,
                str(issue.get("record", "")),
                issue["issue_type"],
                "WARNING",
                issue["details"]
            ))

        cursor.executemany(sql, values)

        conn.commit()

        return cursor.rowcount

    finally:
        cursor.close()
        conn.close()
