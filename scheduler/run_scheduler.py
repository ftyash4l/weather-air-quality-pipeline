from apscheduler.schedulers.blocking import BlockingScheduler
from pipeline.main_pipeline import run_pipeline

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

    print("Starting Weather and Air Quality Scheduler...")

    # Run pipeline once when scheduler starts
    run_pipeline()

    print("Next execution will happen after one hour.")

    try:
        scheduler.start()

    except (KeyboardInterrupt, SystemExit):
        print("Scheduler stopped.")