from apscheduler.schedulers.blocking import BlockingScheduler
from pipeline.main_pipeline import run_pipeline
from datetime import datetime, timedelta
# Create scheduler
scheduler = BlockingScheduler(
    timezone="Asia/Kolkata"
)

# Schedule pipeline to run every hour
scheduler.add_job(
    run_pipeline,
    trigger="interval",
    hours=1,
    id="weather_pipeline",
    max_instances=1,
    coalesce=True
)

if __name__ == "__main__":

    print("\n========================================")
    print("   WEATHERIQ SCHEDULER STARTING")
    print("========================================")

    print("Running initial ETL pipeline...")

    run_pipeline()

    next_execution = datetime.now() + timedelta(hours=1)

    print("\nInitial pipeline completed successfully.")
    print("Scheduler Status: RUNNING")
    print("Next Execution:", next_execution.strftime("%d-%m-%Y %I:%M:%S %p"))
    print("Execution Frequency: Every 1 Hour")

    try:
        scheduler.start()

    except (KeyboardInterrupt, SystemExit):
        print("\nWeatherIQ Scheduler stopped.")