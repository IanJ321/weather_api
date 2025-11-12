from base_api import BaseAPI
from datetime import datetime
import requests

class APIWeather(BaseAPI):
    def __init__(self, api_key):
        super().__init__("https://api.openweathermap.org/data/2.5/weather", api_key)

    def get_weather(self, query, units="metric"):
        if "," in query:
            try:
                lat, lon = map(float, query.split(","))
                params = {
                    "lat": lat,
                    "lon": lon,
                    "appid": self.api_key,
                    "units": units
                }
            except ValueError:
                print("Invalid coordinates. Use format: lat,lon (e.g., 40.7,-74.0)")
                return None
        else:
            params = {
                "q": query,
                "appid": self.api_key,
                "units": units
            }

        try:    
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            return self.parse_weather_data(data)
        
        except requests.exceptions.RequestException as e:
            print(f"Network error: {e}")
            return None
        except KeyError as e:
            print(f"Missing data in response: {e}")
            return None
    
def parse_weather_data(self, data):
    try:
        city = data.get("name", "Unknown")
        country = data["sys"].get("country", "N/A")
        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M:%S")
        sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M:%S")
        description = data["weather"][0]["description"].capitalize()

        return {
            "city": city,
            "country": country,
            "temp": temp,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "sunrise": sunrise,
            "sunset": sunset,
            "description": description
        }
    except KeyError as e:
        print(f"Missing key in data: {e}")
        return None
