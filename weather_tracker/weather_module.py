# ---------------------------------------------------------
# This file defines the Weather class.
# It is used to represent weather information for a city.
# Each Weather object stores details like:
#   - city name
#   - temperature
#   - weather condition (e.g., Sunny, Cloudy)
#   - humidity %
#   - wind speed
#   - last updated time
# The __str__ method makes it easy to print the object
# in a nicely formatted way.
# ---------------------------------------------------------

class Weather:
    # Constructor: initializes a Weather object with given attributes
    def __init__(self, city, temperature, condition, humidity, wind_speed, last_updated):
        self.city = city                  # Name of the city (e.g., "Chennai")
        self.temperature = temperature    # Temperature in Celsius (e.g., 33.0)
        self.condition = condition        # Text condition (e.g., "Partly cloudy")
        self.humidity = humidity          # Humidity percentage (e.g., 70)
        self.wind_speed = wind_speed      # Wind speed in km/h (e.g., 15.0)
        self.last_updated = last_updated  # Last updated datetime string

    # Special method: when we use print(weather_object),
    # this method is automatically called.
    def __str__(self):
        """Return formatted weather info when printed."""
        # Format the string with all weather details
        return (f"{self.city}: Temp = {self.temperature}°C, "
                f"Condition = {self.condition}, "
                f"Humidity = {self.humidity}%, "
                f"Wind = {self.wind_speed} km/h, "
                f"Last Updated = {self.last_updated}")
