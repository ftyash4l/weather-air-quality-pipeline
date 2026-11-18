from extraction.geocoding_api import search_location

location = input("Enter location to search: ")

results = search_location(location)

if not results:

    print("No locations found.")

else:

    print("\nLOCATION SEARCH RESULTS\n")

    for place in results:

        print("Name:", place.get("name"))
        print("State:", place.get("admin1"))
        print("Country:", place.get("country"))
        print("Latitude:", place.get("latitude"))
        print("Longitude:", place.get("longitude"))
        print("Timezone:", place.get("timezone"))

        print("-" * 40)