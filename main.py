import os
import requests
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("API_KEY")

print("=" * 45)
print("        WEATHER APP (CLI)")
print("=" * 45)

while True:

    city = input("\nEnter city name (or type 'exit' to quit): ").strip()

    # Check if the user entered nothing
    if city == "":
        print("❌ Please enter a city name.")
        continue

    # Exit the program
    if city.lower() == "exit":
        print("\n👋 Thank you for using the Weather App!")
        print("Have a great day!")
        break

    # API URL
    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"q={city}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if data["cod"] == 200:

            city_name = data["name"]
            country = data["sys"]["country"]

            temperature = data["main"]["temp"]
            feels_like = data["main"]["feels_like"]
            humidity = data["main"]["humidity"]

            condition = data["weather"][0]["description"].title()

            wind_speed = data["wind"]["speed"]

            print("\n" + "=" * 45)
            print("            WEATHER REPORT")
            print("=" * 45)

            print(f"📍 City        : {city_name}, {country}")
            print(f"🌡 Temperature : {temperature} °C")
            print(f"🥵 Feels Like  : {feels_like} °C")
            print(f"💧 Humidity    : {humidity}%")
            print(f"☁ Condition   : {condition}")
            print(f"🌬 Wind Speed  : {wind_speed} m/s")

            print("=" * 45)

        else:
            print("\n❌ City not found. Please enter a valid city name.")

    except requests.exceptions.ConnectionError:
        print("\n❌ No internet connection.")

    except requests.exceptions.Timeout:
        print("\n❌ Request timed out.")

    except Exception as e:
        print(f"\n❌ Something went wrong: {e}")