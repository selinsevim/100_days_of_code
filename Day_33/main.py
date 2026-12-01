import requests

# GET helps us to get the data we want from the API Endpoint
response = requests.get(url="http://api.open-notify.org/iss-now.json")
print(response)  # that print 200 as reponse code
# 1XX : hold on
# 2XX: here you go, it is about to come
# 3XX: you dont have permission to see
# 4XX: not succesful
# 5XX: maybe the server is down
print(response.status_code)  # only gives the number
response.raise_for_status()  # this raises exception

data = response.json()
latitude = data["iss_position"]["latitude"]
longitude = data["iss_position"]["longitude"]

# create a tuple
iss_positions = (latitude, longitude)
print(iss_positions)
