import json
import urllib.request
import urllib.parse

city = input("Enter city name: ")

try:
    city_url = (
        "https://geocoding-api.open-meteo.com/v1/search?"
        + urllib.parse.urlencode({"name": city, "count": 1})
    )

    with urllib.request.urlopen(city_url, timeout=10) as response:
        location = json.loads(response.read().decode())

    if "results" not in location:
        print("City not found!")

    else:
        place = location["results"][0]
        latitude = place["latitude"]
        longitude = place["longitude"]

        temperature_url = (
            "https://api.open-meteo.com/v1/forecast?"
            + urllib.parse.urlencode({
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m"
            })
        )

        with urllib.request.urlopen(temperature_url, timeout=10) as response:
            data = json.loads(response.read().decode())

        temperature = data["current"]["temperature_2m"]

        print("\nTemperature Report")
        print("City:", place["name"])
        print("Temperature:", temperature, "°C")

except Exception:
    print("Temperature service unavailable. Please try again.")