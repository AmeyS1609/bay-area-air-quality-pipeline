import requests
import json

cordinates = (37.3382,-121.8863)

cities = {"San Jose"}

url_temp = "https://api.open-meteo.com/v1/forecast"

queries = {"latitude":cordinates[0],"longitude":cordinates[1],"hourly":"temperature_2m,relative_humidity_2m","forecast_days":1,"timezone":"America/Los_Angeles"}

response_temp = requests.get(url_temp, params=queries, timeout=10)

print(response_temp.status_code)

data_temp = response_temp.json()

print(json.dumps(data_temp,indent=2))

hourly_timestamps = data_temp["hourly"]["time"]
hourly_temparature = data_temp["hourly"]["temperature_2m"]
hourly_humidity = data_temp["hourly"]["relative_humidity_2m"]
