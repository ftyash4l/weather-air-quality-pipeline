from loading.city_storage import get_all_cities

cities = get_all_cities()

print("TOTAL CITIES:", len(cities))

for city in cities:

    print("\nCity:", city["name"])
    print("City ID:", city["id"])
    print("Location ID:", city["location_id"])
    print("Latitude:", city["latitude"])
    print("Longitude:", city["longitude"])