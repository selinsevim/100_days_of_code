import requests
from datetime import datetime
import smtplib
import time

MY_LAT = 48.775845  # Your latitude
MY_LONG = 9.182932  # Your longitude

my_email = "selinlearns93@gmail.com"
receiver_email = "selinlearns@yahoo.com"
password = "ttfcasebstlwzkbi"


# Your position is within +5 or -5 degrees of the ISS position.
def check_proximity():
    response = requests.get(url="http://api.open-notify.org/iss-now.json")
    response.raise_for_status()
    data = response.json()
    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])

    distance_lat = abs(MY_LAT - iss_latitude)
    distance_lng = abs(MY_LONG - iss_longitude)
    print(distance_lat)
    print(distance_lng)
    if distance_lng <= 5 and distance_lat <= 5:
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=my_email, password=password)
            connection.sendmail(
                from_addr=my_email,
                to_addrs=receiver_email,
                msg="Subject:Look up the sky\n\nISS is passing, look up the sky!",
            )
    else:
        return False


parameters = {
    "lat": MY_LAT,
    "lng": MY_LONG,
    "formatted": 0,
}

response = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
response.raise_for_status()
data = response.json()
sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])

time_now = datetime.now()
hour = time_now.hour

# If the ISS is close to my current position
# and it is currently dark
# Then send me an email to tell me to look up.
# BONUS: run the code every 60 seconds.


# check if it is night time now
if hour >= sunset:
    check_proximity()
elif hour <= sunrise:
    check_proximity()
else:
    print("It is bright outside")
