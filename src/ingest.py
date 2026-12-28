import requests
import json

coordinates = (37.3382,-121.8863)

cities = {"San Jose"}

url_temp = "https://api.open-meteo.com/v1/forecast"
url_aq = "https://air-quality-api.open-meteo.com/v1/air-quality"


queries_temp = {"latitude":coordinates[0],"longitude":coordinates[1],"hourly":"temperature_2m,relative_humidity_2m","forecast_days":1,"timezone":"America/Los_Angeles"}
queries_ap = {"latitude":coordinates[0],"longitude":coordinates[1],"hourly":"pm2_5,pm10,us_aqi","forecast_days":1,"timezone":"America/Los_Angeles"}

response_temp = requests.get(url=url_temp, params=queries_temp, timeout=10)
response_aq = requests.get(url=url_aq, params=queries_ap,timeout=10)

response_temp.raise_for_status()
response_aq.raise_for_status()

data_temp = response_temp.json()
data_aq = response_aq.json()

print("Weather data (formatted JSON):",json.dumps(data_temp,indent=2))
print("Air Quality data (formatted JSON):",json.dumps(data_aq,indent=2))

hourly_timestamps_temp = data_temp["hourly"]["time"]
hourly_temperature = data_temp["hourly"]["temperature_2m"]
hourly_humidity = data_temp["hourly"]["relative_humidity_2m"]

hourly_timestamps_aq = data_aq["hourly"]["time"]
hourly_pm2_5 = data_aq["hourly"]["pm2_5"]
hourly_pm10 = data_aq["hourly"]["pm10"]
hourly_us_aqi = data_aq["hourly"]["us_aqi"]

weather = {"Timestamps":hourly_timestamps_temp,"Temperature":hourly_temperature,"Humidity":hourly_humidity}
air_quality = {"Timestamps":hourly_timestamps_aq,"PM2.5":hourly_pm2_5,"PM10":hourly_pm10,"US AQI":hourly_us_aqi}
