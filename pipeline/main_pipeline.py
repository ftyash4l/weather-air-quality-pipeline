from extraction.weather_api import fetch_weather
from extraction.air_quality_api import fetch_air_quality
from loading.city_storage import get_all_cities
from monitoring.pipeline_logger import (
    start_pipeline_log,
    finish_pipeline_log
)

from transformation.validation import (
    validate_weather_data,
    validate_air_quality_data
)

from transformation.transform import (
    transform_weather_data,
    transform_air_quality_data,
    combine_forecast_data
)

from loading.raw_storage import save_raw_response
from loading.forecast_storage import save_forecasts

from transformation.validation import (
    check_weather_quality,
    check_air_quality
)

from loading.quality_storage import save_quality_issues

def run_pipeline():

    print("\n========== PIPELINE STARTED ==========\n")

    # Start monitoring
    run_id = start_pipeline_log()

    rows_loaded = 0
    rows_rejected = 0

    successful_cities = 0
    failed_cities = 0

    error_messages = []

    try:

        cities = get_all_cities()

        print("Total cities to process:", len(cities))

        for city in cities:

            city_id = city["id"]
            location_id = city["location_id"]

            latitude = float(city["latitude"])
            longitude = float(city["longitude"])

            city_name = city["name"]

            print(f"\n========== PROCESSING {city_name.upper()} ==========\n")

            try:
                # STEP 1: EXTRACTION
                print("Fetching weather data...")
                weather = fetch_weather(latitude, longitude)

                print("Fetching air quality data...")
                air = fetch_air_quality(latitude, longitude)

                # STEP 2: VALIDATION
                print("Validating API responses...")

                weather_errors = validate_weather_data(weather)
                air_errors = validate_air_quality_data(air)

                if weather_errors or air_errors:
                    raise ValueError(
                        weather_errors + air_errors
                    )

                print("Both API responses are valid!")

                # STEP 3: RAW STORAGE
                print("Saving raw API responses...")

                save_raw_response(city_id, "weather", weather)
                save_raw_response(city_id, "air_quality", air)

                # STEP 4: TRANSFORMATION
                print("Transforming data...")

                weather_records = transform_weather_data(weather)
                air_records = transform_air_quality_data(air)

                # STEP 4: DATA QUALITY CHECKS
                print("Checking weather data quality...")

                weather_issues = check_weather_quality(weather_records)

                print("Checking air quality data quality...")

                air_issues = check_air_quality(air_records)

                print("Weather quality issues:", len(weather_issues))
                print("Air quality issues:", len(air_issues))


                # STEP 5: SAVE QUALITY ISSUES

                if weather_issues:

                    save_quality_issues(
                        issues=weather_issues,
                        pipeline_run_id=run_id,
                        city_id=city_id,
                        location_id=location_id,
                        source="weather",
                        table_name="forecasts"
                    )

                if air_issues:

                    save_quality_issues(
                        issues=air_issues,
                        pipeline_run_id=run_id,
                        city_id=city_id,
                        location_id=location_id,
                        source="air_quality",
                        table_name="forecasts"
                    )

                print("Data quality monitoring completed!")


                combined_records = combine_forecast_data(
                    weather_records,
                    air_records
                )

                if not combined_records:
                    raise ValueError(
                        "No matching forecast records found"
                    )

                print("Combined records:", len(combined_records))

                # STEP 5: LOADING
                print("Saving forecasts to MySQL...")

                save_forecasts(
                    city_id,
                    location_id,
                    combined_records
                )

                # Count records after successful storage
                rows_loaded += len(combined_records)

                successful_cities += 1

                print(f"{city_name} completed successfully!")

            except Exception as error:

                failed_cities += 1

                error_message = f"{city_name}: {str(error)}"
                error_messages.append(error_message)

                print(f"{city_name} failed!")
                print("Error:", error)

        # Determine final pipeline status
        if failed_cities == 0 and successful_cities > 0:
            status = "SUCCESS"

        elif successful_cities > 0:
            status = "PARTIAL"

        else:
            status = "FAILED"

        print("\n========== PIPELINE SUMMARY ==========")
        print("Successful cities:", successful_cities)
        print("Failed cities:", failed_cities)
        print("Forecast records processed:", rows_loaded)

        # Finish monitoring
        finish_pipeline_log(
            run_id=run_id,
            status=status,
            rows_loaded=rows_loaded,
            rows_rejected=rows_rejected,
            error_message="; ".join(error_messages) if error_messages else None
        )

        print("\nFinal Pipeline Status:", status)
        print("\n========== PIPELINE FINISHED ==========\n")

    except Exception as error:

        print("Pipeline failed:", error)

        finish_pipeline_log(
            run_id=run_id,
            status="FAILED",
            rows_loaded=rows_loaded,
            rows_rejected=rows_rejected,
            error_message=str(error)
        )


if __name__ == "__main__":
    run_pipeline()