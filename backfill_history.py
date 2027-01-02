import requests
import pandas as pd

# Example: Navi Mumbai coordinates
cities = {
    "Navi Mumbai": (19.0330, 73.0297),
    "Delhi": (28.6139, 77.2090),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Kolkata": (22.5726, 88.3639)
}

all_data = []

for city, (lat, lon) in cities.items():
    url = (
        f"https://archive-api.open-meteo.com/v1/archive?"
        f"latitude={lat}&longitude={lon}"
        f"&start_date=2024-01-01&end_date=2026-12-31"
        f"&daily=temperature_2m_mean,relative_humidity_2m_mean,precipitation_sum"
        f"&timezone=Asia%2FKolkata"
    )
    res = requests.get(url).json()
    df = pd.DataFrame(res["daily"])
    df["city"] = city
    all_data.append(df)

final_df = pd.concat(all_data, ignore_index=True)
final_df.to_csv("historical_2024_2026.csv", index=False)
print("Saved 2024-2026 data!")







