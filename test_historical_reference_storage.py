from extraction.historical_reference_api import fetch_historical_weather

from transformation.transform import transform_historical_data

from loading.historical_reference_storage import save_historical_reference


latitude = 19.03
longitude = 73.03

start_date = "2025-01-01"
end_date = "2025-01-07"

print("Fetching ERA5 reference data...")

data = fetch_historical_weather(
    latitude,
    longitude,
    start_date,
    end_date
)

print("Transforming data...")

records = transform_historical_data(data)

print("Total records:", len(records))

print("Saving to MySQL...")

saved = save_historical_reference(
    records,
    city_id=1,
    location_id=1
)

print("Database operation completed.")
print("Affected rows:", saved)