
import requests
import pandas as pd
import json 
import datetime
import time

# 1 - Call the count API

# set time to now and day of week to current integer day of week - Sunday = 0

now=datetime.datetime.now()
print("Today is " + str(now))
day_of_week=int(time.strftime('%u'))
print("Day of week is " + str(day_of_week))
date=time.strftime('%Y-%m-%d')
print("Date is "+date)
date="2026-01-25"

# for testing purposes, if the script is run more than once per Monday it doesn't update the week
#with open('run.txt','r') as infile:
#    data="yes"

# 1.1 - api_key="ee053713-685c-4faf-a748-0756a350dfb7"
url_count="https://api.hevyapp.com/v1/workouts/count"
headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
response_count=requests.get(url_count, headers=headers)

# 1.2 - extract new workout count

workout_count_new=int(response_count.json()['workout_count'])
print("New workout count is " + str(workout_count_new))

# 1.3 - extract latest workout data

url_workout="https://api.hevyapp.com/v1/workouts/events?page=1&pageSize=5&since="+str(date)+"T00%3A00%3A00Z"
print(url_workout)
headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
response_workout=requests.get(url_workout, headers=headers)

# extract workout title 
results = response_workout.json()["events"]
if results and len(results) > 0:
    first_result = results[0]
    workout = first_result.get("workout", {})
    latest_workout_title=workout.get("title",{})
    print(latest_workout_title) 

# 2.1 - read workout count JSON file and parse contents
with open('/Users/frasercampbell/Documents/VSCode/PythonScripts/HevyApi/pointsFile.json', 'r') as file:
    python_obj = json.load(file)

# 2.2 - extract key:value pairs
# set key:value pairs
workout_count_old=int(python_obj['workout_count'])
week=int(python_obj['week'])
points=int(python_obj['points'])
active_week_points=int(python_obj['active_week_points'])
active_week_bonus_points=int(python_obj['active_week_bonus_points'])
print("Old workout count is " + str(workout_count_old))
print("Current number of points total is " + str(points))
print("Active week's points is currently at " + str(active_week_points))
print("Active week's bonus points is currently at " + str(active_week_bonus_points))

# calculate what week we are in
if day_of_week==1 :
    week=week+1
else:
    week=week

print("We are now on week " + str(week))

# reset active week points on a Monday (1)
if day_of_week == 1:
    active_week_points=0
    points=0
    print("Start of New Week, active week points reset to " + str(active_week_points))
else:
    active_week_points=active_week_points
    
# calculate if points are due

if workout_count_new > workout_count_old and active_week_points < 3:
    print("One more point!")
    active_week_points=active_week_points+1 
    points=points+1
else:
    print("No more points for you!")
    active_week_points=active_week_points

print("New points total is " + str(points))
print("New active week points total is " + str(active_week_points))

# see if a bonus point is applicable

if "ola" and "week" and str(week) in latest_workout_title.lower():
    active_week_bonus_points=active_week_bonus_points+1
    print("New active week bonus points is "+str(active_week_bonus_points))
else:
    print("Latest workout is not OLA compliant - no more bonus points for you!")

# calculate if the active_week_bonus_threshold has been met
if active_week_bonus_points == 2:
    points=points+2
    print("Congratulations! You have recieved a bonus!")
else: 
    print("Bonus threshold has not been met.")
    

python_obj['points']=points
python_obj['week']=week
python_obj['workout_count']=workout_count_new
python_obj['active_week_points']=active_week_points
python_obj['active_week_bonus_points']=active_week_bonus_points

#with open("/Users/frasercampbell/Documents/VSCode/PythonScripts//HevyApi/pointsFile.json","w") as file:
#        json.dump(python_obj,file)

# End