"""
Developer:      Ian Jung
Date Created:   08 November 2025

Description:    Python weather API program for current location and weather
"""

import os
from dotenv import load_dotenv
from api_weather import APIWeather

load_dotenv()

class main():
    def __init__(self):
        api_key = os.getenv("OWM_API_KEY")

        if not api_key:
            raise ValueError("Error: Missing API key in .env file (OWM_API_KEY)")
        
        self.weather_api = APIWeather(api_key)
        
    def run(self):
        print("--- Welcome to the Weather App ---")
        print("Enter a city name or coordinates (latitude,longitude) to get the current weather in that area.")

        while True:
            query = input("\nEnter a city name or coordinates (or type 'exit' to quit): ").strip()
            if not query:
                print("Please enter a city name or coordinates.")
                continue
            if query.lower() == "exit":
                print("Goodbye!")
                break

            while True:
                unit_choice = input("Choose units: (C)elsius or (F)ahrenheit: ").strip().upper()
                if unit_choice in ["C", "F"]:
                    break
                print("Invalid choice. Please enter 'C' or 'F'.")
            
            units = "metric" if unit_choice == "C" else "imperial"
            weather_data = self.weather_api.get_weather(query, units)
            if weather_data:
                self.display_weather(weather_data, units)

def display_weather(self, data, units):
    unit_symbol = "C" if units == "metric" else "F"
    print("\n--- Current Weather ---")
    print(f"Location: {data['city']}, {data['country']}")
    print(f"Condition: {data['description']}")
    print(f"Temperature: {data['temp']}{unit_symbol}")
    print(f"Humidity: {data['humidity']}%")
    print(f"Wind Speed: {data['wind_speed']} m/s")
    print(f"Sunrise: {data['sunrise']}")
    print(f"Sunset: {data['sunset']}")

if __name__ == "__main__":
    try:
        app = main()
        app.run()
    except ValueError as e:
        print(e)