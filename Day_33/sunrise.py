import requests

STUTTGART_LAT = 48.775845
STUTTGART_LNG = 9.182932

parameters = {
    "lat": STUTTGART_LAT,
    "lng": STUTTGART_LNG,
}

response = requests.get(url="https://api.sunrise-sunset.org/v2", params=parameters)
response.raise_for_status()
data = response.json()

sunrise = data["sunrise"]
sunset = data["sunset"]

sunrise = sunrise.split("T")[1].split(":")
print(sunrise)
