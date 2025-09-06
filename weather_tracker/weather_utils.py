# ---------------------------------------------------------
# This file contains utility functions to work with WeatherAPI.
# It:
#   - Loads API key from .env file
#   - Defines BASE_URL for WeatherAPI endpoint
#   - Implements fetch_weather(city) to call the API,
#     parse response, and return a Weather object.
# ---------------------------------------------------------

import os                  # For accessing environment variables (API key)
import requests            # For making HTTP requests to WeatherAPI
from dotenv import load_dotenv   # To load variables from .env file into environment
from weather_module import Weather  # Import the Weather class to create objects

# Load variables from .env file into environment
load_dotenv()

# Get API key from environment variable WEATHER_API_KEY
# (Make sure .env file contains: WEATHER_API_KEY=your_key_here)
API_KEY = os.getenv("WEATHER_API_KEY")

# Base URL for WeatherAPI's current weather endpoint
BASE_URL = "http://api.weatherapi.com/v1/current.json"

def fetch_weather(city: str):
    """
    Fetch weather data for a city and return a Weather object.
    If error occurs, returns None.
    """
    try:
        # Build request URL with API key and city
        # Example: http://api.weatherapi.com/v1/current.json?key=XYZ&q=Chennai&aqi=no
        url = f"{BASE_URL}?key={API_KEY}&q={city}&aqi=no"

        # Send GET request to the API with 5 seconds timeout
        r = requests.get(url, timeout=5)

        # Raise HTTPError if response status is not 200 (OK)
        r.raise_for_status()

        # Convert response JSON into Python dictionary
        data = r.json()

        # Extract location and current weather details
        location = data["location"]
        current = data["current"]

        # Create and return a Weather object using extracted data
        return Weather(
            city=location["name"],                   # e.g., "Chennai"
            temperature=current["temp_c"],           # e.g., 33.0
            condition=current["condition"]["text"],  # e.g., "Partly cloudy"
            humidity=current["humidity"],            # e.g., 70
            wind_speed=current["wind_kph"],          # e.g., 15.0
            last_updated=current["last_updated"]     # e.g., "2025-09-06 17:00"
        )

    except Exception as e:
        # Print error if something goes wrong (invalid city, bad API key, etc.)
        print(f"Error fetching weather for {city}: {e}")
        return None
