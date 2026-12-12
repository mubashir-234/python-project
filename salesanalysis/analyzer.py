import os
import sys
import requests as r


try:
    def get_weather(latitude,longitude):
     response=r.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m")
     data=response.json()
     return data['current']['temperature_2m']

except Exception as e:
   print(f"Error occurred while fetching weather data:{e}")



# Build the API URL with our parameters




# Make the request



# if os.path.exists("data"):
#     print("data directory exists")
#     print("list of files in data directory:")
#     files=os.listdir("data")
#     for fil in files:
#         print(fil)
# else:
#     print("data directory does not exist")