import requests
import os

API_ID = os.environ.get("API_ID")
NUTRITION_API_KEY = os.environ.get("API_NUT_KEY")
BASE_URL = "https://app.100daysofpython.dev"
AGE = 33
WEIGHT = 70
HEIGHT = 163
GENDER = "female"

headers = {"x-app-id": API_ID, "x-app-key": NUTRITION_API_KEY}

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
print(query_response.text)
