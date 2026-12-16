
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("key")

while True:

    city = input("\nEnter city (or exit to stop): ").strip()

    if city.lower() == "exit":
        print("Weather App Closed!")
        break

    if not city:
        print("Please enter city name!")
        continue

    try:
        url = "https://api.openweathermap.org/data/2.5/weather"

        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"
        }

        response = requests.get(url, params=params)
        response.raise_for_status()

        result = response.json()

        print("\n--- Current Weather ---")
        print("City:", result["name"])
        print("Country:", result["sys"]["country"])
        print("Temperature:", result["main"]["temp"], "°C")
        print("Feels Like:", result["main"]["feels_like"], "°C")
        print("Minimum Temperature:", result["main"]["temp_min"], "°C")
        print("Maximum Temperature:", result["main"]["temp_max"], "°C")
        print("Humidity:", result["main"]["humidity"], "%")
        print("Pressure:", result["main"]["pressure"], "hPa")
        print("Weather:", result["weather"][0]["description"])
        print("Wind Speed:", result["wind"]["speed"], "m/s")
        print("Cloudiness:", result["clouds"]["all"], "%")
        print("Visibility:", result.get("visibility", "N/A"), "meters")

        print("\n--- Full JSON Data ---")
        print(json.dumps(result, indent=4))

    except requests.exceptions.ConnectionError:
        print("Internet connection error!")

    except requests.exceptions.HTTPError:
        print("API Error:", response.status_code)
        print(response.text)

    except Exception as err:
        print("ERROR:", err)
