# Live Weather App using OpenWeather API

A Python command-line application that retrieves live weather information and a five-day forecast for a city using the OpenWeather API.

## Features
- Current temperature in Celsius
- Feels-like temperature, humidity, weather description and wind speed
- Five-day forecast with date, temperature and description
- Handles unknown cities, invalid API keys and network errors
- Reads the API key from a local `.env` file (not from the source code)

## Requirements
- Python 3.9 or later
- A free OpenWeather account and API key
- Internet connection

## Setup

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create a file named `.env` in the project folder.
5. Add your own API key to `.env`:

   ```text
   OPENWEATHER_KEY=your_actual_api_key
   ```

6. Run the app:

   ```bash
   python main.py
   ```

7. Enter a city name (for example, Chennai). Press Enter on an empty prompt to exit.

## Security
The API key is stored locally in `.env`. The `.gitignore` file excludes `.env` from Git, so the key should not be uploaded to GitHub. Never paste your real key into source code, screenshots, README files or public repositories. If a key is exposed, revoke it and create a new one.

## API endpoints
- Current weather: `https://api.openweathermap.org/data/2.5/weather`
- Five-day forecast: `https://api.openweathermap.org/data/2.5/forecast`

The app uses `units=metric` to display temperatures in Celsius.

## Testing
Test with at least five city names, including a valid city and an intentionally invalid city name. Actual values depend on live API responses and weather conditions.
