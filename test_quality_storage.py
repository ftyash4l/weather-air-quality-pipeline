from loading.quality_storage import save_quality_issues

sample_issues = [
    {
        "record": 1,
        "issue_type": "INVALID_HUMIDITY",
        "details": "Humidity outside 0-100%"
    },
    {
        "record": 2,
        "issue_type": "NEGATIVE_VALUE",
        "details": "Negative precipitation"
    }
]

saved = save_quality_issues(
    issues=sample_issues,
    pipeline_run_id=None,
    city_id=1,
    location_id=1,
    source="weather",
    table_name="forecasts"
)

print("Quality issues saved:", saved)