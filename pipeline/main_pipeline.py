from extraction.weather_api import fetch_weather
from extraction.air_quality_api import fetch_air_quality
from loading.city_storage import get_all_cities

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

def run_pipeline():

    print("\n========== PIPELINE STARTED ==========\n")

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

            combined_records = combine_forecast_data(
                weather_records,
                air_records
            )

            if not combined_records:
                raise ValueError("No matching forecast records found")

            print("Combined records:", len(combined_records))

            # STEP 5: LOADING
            print("Saving forecasts to MySQL...")

            save_forecasts(
                city_id,
                location_id,
                combined_records
            )

            print(f"{city_name} completed successfully!")

        except Exception as error:

            print(f"{city_name} failed!")
            print("Error:", error)

    print("\n========== ALL CITY PROCESSING FINISHED ==========\n")


if __name__ == "__main__":
    run_pipeline()