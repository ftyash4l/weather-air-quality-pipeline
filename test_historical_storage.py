
from extraction.previous_runs_api import fetch_previous_weather
from loading.historical_storage import save_historical_forecasts
from loading.city_storage import get_all_cities


# STEP 1: Get Navi Mumbai city details
cities = get_all_cities()

city = next(
    (c for c in cities if c["name"] == "Navi Mumbai"),
    None
)

if city is None:
    raise ValueError("Navi Mumbai not found in database")

city_id = city["id"]
location_id = city["location_id"]


# STEP 2: Fetch previous forecast data
print("Fetching previous forecast data...")

data = fetch_previous_weather(
    float(city["latitude"]),
    float(city["longitude"])
)

hourly = data["hourly"]


# STEP 3: Transform API response
records = []

timestamps = hourly["time"]

for i in range(len(timestamps)):

    record = {
        "forecast_date": timestamps[i],

        "temperature_c":
            hourly["temperature_2m_previous_day1"][i],

        "humidity_pct":
            hourly["relative_humidity_2m_previous_day1"][i],

        "precipitation_mm":
            hourly["precipitation_previous_day1"][i],

        "wind_speed_kmh":
            hourly["wind_speed_10m_previous_day1"][i]
    }

    records.append(record)


print("Records prepared:", len(records))


# STEP 4: Save records to MySQL
saved = save_historical_forecasts(
    city_id=city_id,
    location_id=location_id,
    records=records,
    lead_days=1
)

print("Historical forecast records processed:", saved)

print("Historical forecast storage completed!")
