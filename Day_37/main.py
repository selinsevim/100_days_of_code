import requests
from datetime import date

TOKEN = "dfvnkdnfvkjfd"
USERNAME = "selinsevims1993"

USER_ENDPOINT = "https://pixe.la/v1/users"
GRAPH_ENDPOINT = f"{USER_ENDPOINT}/{USERNAME}/graphs"
POSTING_ENDPOINT = f"{USER_ENDPOINT}/{USERNAME}/graphs/graph2"

# Create user
user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes",
}


# user_response = requests.post(USER_ENDPOINT, json=user_params)
# print(user_response.text)

# Create graphs
graph_params = {
    "id": "graph2",
    "name": "Cycling Graph",
    "unit": "km",
    "type": "float",
    "color": "ajisai",
}

headers = {"X-USER-TOKEN": TOKEN}

graph_response = requests.post(GRAPH_ENDPOINT, json=graph_params, headers=headers)
print(graph_response.text)

# Post a pixed
today = str(date.today()).replace("-", "")
print(today)

pixel_params = {
    "date": today,
    "quantity": "10",
}

post_pixel = requests.post(POSTING_ENDPOINT, json=pixel_params, headers=headers)
print(post_pixel.text)
