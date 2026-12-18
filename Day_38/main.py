import requests
import os
import datetime as dt

API_ID = os.environ.get("API_ID")
NUTRITION_API_KEY = os.environ.get("API_NUT_KEY")
BASE_URL = "https://app.100daysofpython.dev"
SHEETY_URL = (
    "https://api.sheety.co/210cccf5b86acda0ee013091d5a6c9a8/withoutTracking/workouts"
)
SHEETY_TOKEN = os.environ.get("SHEETY_TOKEN")
AGE = 33
WEIGHT = 70
HEIGHT = 163
GENDER = "female"

headers = {
    "Content-Type": "application/json",
    "x-app-id": API_ID,
    "x-app-key": NUTRITION_API_KEY,
}

exercise_url = f"{BASE_URL}/v1/nutrition/natural/exercise"

query_input = str(input("Tell me which exercises you did: "))

query = {
    "query": query_input,
    "weight_kg": WEIGHT,
    "height_cm": HEIGHT,
    "age": AGE,
    "gender": GENDER,
}

query_response = requests.post(exercise_url, headers=headers, json=query)
result = query_response.json()

print(result["exercises"][0])

sheety_param = {
    "workout": {
        "date": dt.datetime.today().strftime("%d/%m/%Y"),
        "time": dt.datetime.now().strftime("%X"),
        "exercise": result["exercises"][0]["name"].title(),
        "duration": result["exercises"][0]["duration_min"],
        "calories": result["exercises"][0]["nf_calories"],
    }
}

# Bearer Authentification
bearer_headers = {"Authorization": f"Bearer {SHEETY_TOKEN}"}

sheety_response = requests.post(SHEETY_URL, json=sheety_param, headers=bearer_headers)
print(sheety_response.json())
