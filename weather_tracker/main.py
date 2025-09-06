from weather_utils import fetch_weather
# Import the fetch_weather function which calls WeatherAPI and
# returns a Weather object for a given city

def main():
    # cities array to store all the city names entered by user
    cities = []
    print("Enter city names (type 'done' to finish):")

    # Take user input until 'done' is typed
    while True:
        city = input("City: ").strip()   # remove extra spaces from input
        if city.lower() == "done":       # stop loop if user enters 'done'
            break
        if city:                         # if input is not empty
            cities.append(city)          # add it to the cities list

    # Print report header
    print("\nWeather Report:")
    print("-" * 120)

    # For each city, fetch weather and display
    for city in cities:
        weather = fetch_weather(city)     # Call API and get Weather object
        if weather:                       # If API call was successful
            print(weather)                # Prints nicely (uses __str__ in Weather class)
            print("-" * 120)              # Print separator line

# Entry point of program
if __name__ == "__main__":
    main()  # Run the main function
