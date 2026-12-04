import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")
CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def fetch_json(url, city):
    """Request weather data and return JSON, or None if a problem occurs."""
    if not API_KEY:
        print("API key missing. Add OPENWEATHER_KEY to your .env file.")
        return None

    params = {"q": city, "appid": API_KEY, "units": "metric"}
    try:
        response = requests.get(url, params=params, timeout=10)
        if response.status_code == 404:
            print(f"City '{city}' was not found. Check the spelling.")
            return None
        if response.status_code == 401:
            print("Invalid or inactive API key. Check your key and try again later.")
            return None
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("The request timed out. Please try again.")
    except requests.exceptions.RequestException as error:
        print(f"Network/API problem: {error}")
    return None


def show_current_weather(city):
    data = fetch_json(CURRENT_URL, city)
    if not data:
        return

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("\n========== CURRENT WEATHER ==========")
    print(f"City        : {data.get('name', city)}")
    print(f"Temperature : {main.get('temp', 'N/A')} °C")
    print(f"Feels like  : {main.get('feels_like', 'N/A')} °C")
    print(f"Humidity    : {main.get('humidity', 'N/A')}%")
    print(f"Condition   : {weather.get('description', 'N/A').title()}")
    print(f"Wind speed  : {wind.get('speed', 'N/A')} m/s")
    print("=====================================")


def show_five_day_forecast(city):
    data = fetch_json(FORECAST_URL, city)
    if not data:
        return

    # The API returns readings every 3 hours. Prefer the reading near noon
    # for each date, and keep only one reading per day.
    daily = {}
    for item in data.get("list", []):
        date_text = item.get("dt_txt", "")
        if not date_text:
            continue
        date_key = date_text.split(" ")[0]
        hour = int(date_text.split(" ")[1][:2])

        if date_key not in daily or abs(hour - 12) < abs(
            int(daily[date_key]["dt_txt"].split(" ")[1][:2]) - 12
        ):
            daily[date_key] = item

    print("\n============= 5-DAY FORECAST =============")
    print(f"{'Date':<13} {'Temp':<10} Description")
    print("-" * 43)
    for date_key in sorted(daily)[:5]:
        item = daily[date_key]
        temp = item.get("main", {}).get("temp", "N/A")
        description = item.get("weather", [{}])[0].get("description", "N/A").title()
        date_display = datetime.strptime(date_key, "%Y-%m-%d").strftime("%d-%b-%Y")
        print(f"{date_display:<13} {str(temp) + ' °C':<10} {description}")
    print("=" * 43)


def main():
    print("Welcome to the Live Weather App")
    print("Enter a city name to view weather. Press Enter without typing to exit.")

    while True:
        city = input("\nEnter city: ").strip()
        if not city:
            print("Thank you for using the Weather App. Goodbye!")
            break

        show_current_weather(city)
        show_five_day_forecast(city)


if __name__ == "__main__":
    main()
