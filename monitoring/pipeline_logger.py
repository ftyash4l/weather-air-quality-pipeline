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


def start_pipeline_log():

    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO pipeline_runs (
                started_at,
                status
            )
            VALUES (NOW(), 'RUNNING')
        """

        cursor.execute(sql)
        conn.commit()

        run_id = cursor.lastrowid

        return run_id

    finally:
        cursor.close()
        conn.close()


def finish_pipeline_log(
    run_id,
    status,
    rows_loaded=0,
    rows_rejected=0,
    error_message=None
):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = """
            UPDATE pipeline_runs
            SET
                finished_at = NOW(),
                status = %s,
                rows_loaded = %s,
                rows_rejected = %s,
                error_message = %s
            WHERE id = %s
        """

        cursor.execute(
            sql,
            (
                status,
                rows_loaded,
                rows_rejected,
                error_message,
                run_id
            )
        )

        conn.commit()

    finally:
        cursor.close()
        conn.close()