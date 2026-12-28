import requests
import json

cordinates = (37.3382,-121.8863)

cities = {"San Jose"}

url_temp = "https://api.open-meteo.com/v1/forecast"
url_aq = "https://air-quality-api.open-meteo.com/v1/air-quality"


queries_temp = {"latitude":cordinates[0],"longitude":cordinates[1],"hourly":"temperature_2m,relative_humidity_2m","forecast_days":1,"timezone":"America/Los_Angeles"}
queries_ap = {"latitude":cordinates[0],"longitude":cordinates[1],"hourly":"pm2_5,pm10,us_aqi","forecast_days":1,"timezone":"America/Los_Angeles"}

response_temp = requests.get(url=url_temp, params=queries_temp, timeout=10)
response_aq = requests.get(url=url_aq, params=queries_ap,timeout=10)

print("Temparature retrieval status code:",response_temp.status_code)
print("Air Quality retrieval status code:",response_aq.status_code)

data_temp = response_temp.json()
data_aq = response_aq.json()

print("Temparature data JSON as python object:",json.dumps(data_temp,indent=2))
print("Air Quality data JSON as python object:",json.dumps(data_aq,indent=2))

hourly_timestamps_temp = data_temp["hourly"]["time"]
hourly_temparature = data_temp["hourly"]["temperature_2m"]
hourly_humidity = data_temp["hourly"]["relative_humidity_2m"]

hourly_timestamps_aq = data_aq["hourly"]["time"]
hourly_pm2_5 = data_aq["hourly"]["pm2_5"]
hourly_pm10 = data_aq["hourly"]["pm10"]
hourly_us_aqi = data_aq["hourly"]["us_aqi"]

Weather = {"Timestamps":hourly_timestamps_temp,"Temperature":hourly_temparature,"Humidity":hourly_humidity}
Air_quality = {"Timestamps":hourly_timestamps_aq,"PM2.5":hourly_pm2_5,"PM10":hourly_pm10,"US AQI":hourly_us_aqi}
