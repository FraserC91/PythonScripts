import requests
import pandas as pd
import json 
import datetime 
import time

# Call the API
#api_key="ee053713-685c-4faf-a748-0756a350dfb7"
url="https://api.hevyapp.com/v1/workouts/count"
headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
response=requests.get(url, headers=headers)

#with open("response.txt","w") as f:
          #f.write(response.text)

workout_count=response.json()['workout_count']

print(workout_count)

with open('response.txt','r') as infile:
    data=json.load(infile)
    

workout_count_old=data["workout_count"]
print(workout_count_old)

if workout_count>workout_count_old:
    print("One more point!")
else:
    print("No more points for you!")

# End