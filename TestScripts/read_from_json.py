import json
import requests
import time

# 1.1 - api_key="ee053713-685c-4faf-a748-0756a350dfb7"
url_count="https://api.hevyapp.com/v1/workouts/count"
headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
response_count=requests.get(url_count, headers=headers)

# get latest workout count
workout_count_new=int(response_count.json()['workout_count'])
print("New workout count is " + str(workout_count_new))

# if new count > old count continue, or end

# 2.1 - read workout count JSON file and parse contents
with open('/Users/frasercampbell/Documents/VSCode/PythonScripts/HevyApi/pointsFile.json', 'r') as file:
    python_obj = json.load(file)

workout_count_old=int(python_obj['workout_count'])
print("Old workout count is " + str(workout_count_old))

if workout_count_new > workout_count_old:

    # 1.3 - extract latest workout data

    #today=time.strftime('%Y-%m-%d')
    today="2026-01-25"

    url_workout="https://api.hevyapp.com/v1/workouts/events?page=1&pageSize=5&since="+str(today)+"T00%3A00%3A00Z"
    headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
    response_workout=requests.get(url_workout, headers=headers)

    # extract workout title if there is one


    results = response_workout.json()["events"]
    if results and len(results) > 0:
        first_result = results[0]
        workout = first_result.get("workout", {})
        title=workout.get("title",{})
        print(title) 

#week = 2

#if "ola" and "week" and str(week) in title.lower():
#    print("yes")