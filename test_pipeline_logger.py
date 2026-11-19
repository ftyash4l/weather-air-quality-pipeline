from monitoring.pipeline_logger import (
    start_pipeline_log,
    finish_pipeline_log
)

print("Starting test log...")

run_id = start_pipeline_log()

print("Pipeline Run ID:", run_id)

finish_pipeline_log(
    run_id=run_id,
    status="SUCCESS",
    rows_loaded=240,
    rows_rejected=0
)

print("Pipeline log completed successfully!")