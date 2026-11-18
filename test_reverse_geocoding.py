from extraction.reverse_geocoding import reverse_geocode

# Navi Mumbai coordinates
latitude = 19.0771
longitude = 72.9986

data = reverse_geocode(latitude, longitude)

print("Reverse Geocoding Successful!")

print("\nFULL ADDRESS:")
print(data.get("display_name"))

print("\nADDRESS DETAILS:")

address = data.get("address", {})

for key, value in address.items():
    print(key, ":", value)