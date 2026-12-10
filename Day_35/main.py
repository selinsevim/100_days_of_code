import requests
import os

API_KEY = os.environ.get("API_KEY")

parameters = {
    "lat": 48.775845,
    "lon": 9.182932,
    "appid": API_KEY,
    "cnt": 4,
}

five_day_forecast = requests.get(
    url="https://api.openweathermap.org/data/2.5/forecast", params=parameters
)
five_day_forecast.raise_for_status()
data = five_day_forecast.json()

weather_list = data["list"]

will_rain = False
for weather in weather_list:
    id = weather["weather"][0]["id"]
    if id < 700:
        will_rain = True

if will_rain:
    print("Bring your umbrella")
