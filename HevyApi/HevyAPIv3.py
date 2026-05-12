import requests
import pandas as pd
import json 
import datetime
import time

# 1 - Call the API

# 1.1 - api_key="ee053713-685c-4faf-a748-0756a350dfb7"
url="https://api.hevyapp.com/v1/workouts/count"
headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
response=requests.get(url, headers=headers)

# 1.2 - extract new workout count

workout_count_new=response.json()['workout_count']
print(workout_count_new)

# 2 - Extract old workout count

# 2.1 - read JSON file and parse contents
with open('pontsFile3.json', 'r') as file:
    python_obj = json.load(file)

# 2.2 - extract key value pairs
resp=json.loads(python_obj)
print(resp['workout_count'])
with open('response.txt','r') as infile:
    data=json.load(infile)

workout_count_old=workout_count
print(workout_count_old)
