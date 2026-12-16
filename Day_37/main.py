import requests
from datetime import date

TOKEN = "dfvnkdnfvkjfd"
USERNAME = "selinsevims1993"

today = date.today()
today_f = today.strftime("%Y%m%d")
print(today_f)

USER_ENDPOINT = "https://pixe.la/v1/users"
GRAPH_ENDPOINT = f"{USER_ENDPOINT}/{USERNAME}/graphs"
POSTING_ENDPOINT = f"{USER_ENDPOINT}/{USERNAME}/graphs/graph2"
UPDATING_ENDPOINT = f"{USER_ENDPOINT}/{USERNAME}/graphs/graph2/{today_f}"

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
# today = str(date.today()).replace("-", "")
# print(today)


pixel_params = {
    "date": today_f,
    "quantity": "10",
}

post_pixel = requests.post(POSTING_ENDPOINT, json=pixel_params, headers=headers)
print(post_pixel.text)

# Update a pixel

updated_params = {
    "quantity": "15",
}

update_pixel = requests.put(UPDATING_ENDPOINT, json=updated_params, headers=headers)
print(update_pixel.text)

# Delete a pixed

delete_pixel = requests.delete(UPDATING_ENDPOINT, headers=headers)
print(delete_pixel.text)
