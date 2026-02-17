# moudules and global variables
from abc import ABC,abstractmethod
import requests


# abstract class
class WeatherAbstract(ABC):

    @abstractmethod
    def get_current_weather(self,lat,lon):
        pass



# openweather class
class OpenWeaterProvider(WeatherAbstract):
    

    base_url = "https://api.openweathermap.org/data/2.5/weather"


    def __init__(self,api_key):
        self.api_key = api_key

    def get_current_weather(self,lat,lon):

        params = {
            "lat":lat,
            "lon":lon,
            "appid":self.api_key
        }
        response = requests.get(self.base_url,params=params)
        normalize_data = {"temp":response.json()["main"]["temp"],"humidity":response.json()["main"]["humidity"]}
        return normalize_data



# openmateo class
class OpenMateoProvider(WeatherAbstract):
    
    base_url = "https://api.open-meteo.com/v1/forecast"

    def get_current_weather(self, lat, lon):

        params = {
                "latitude":lat,
                "longitude":lon,
                "current":"temperature_2m,relative_humidity_2m"
        }
        response = requests.get(self.base_url,params=params)
        normalize_data = {"temp":response.json()["current"]["temperature_2m"],"humidity":response.json()["current"]["relative_humidity_2m"]}
        return normalize_data



# running the application

# provider = OpenMateoProvider()
provider = OpenWeaterProvider("9a827c53575e00a8b4a0b7e90b027116")
print(provider.get_current_weather(lat=29.79735839076038, lon=52.47231202622485))