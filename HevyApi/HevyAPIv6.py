import requests
import pandas as pd
import json 
import datetime
import time
from openpyxl import load_workbook 

# 1 Check if the program needs to be run

# 1.1 Pull down latest workout count
url_count="https://api.hevyapp.com/v1/workouts/count"
headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
response_count=requests.get(url_count, headers=headers)

# 1.2 Get latest workout count
workout_count_new=int(response_count.json()['workout_count'])
print("New workout count is " + str(workout_count_new))

# 1.3 Get the previous workout count

# 1.3.1 Read from points json file
with open('/Users/frasercampbell/Documents/VSCode/PythonScripts/HevyApi/pointsFile.json', 'r') as file:
    python_obj = json.load(file)

# 1.3.2 Get previous workout count

workout_count_old=int(python_obj['workout_count'])
print("Old workout count is " + str(workout_count_old))

# 1.4 Extract points JSON values
points=int(python_obj['points'])
week=int(python_obj['week'])
active_week_points=int(python_obj['active_week_points'])
active_week_bonus_points=int(python_obj['active_week_bonus_points'])
user=python_obj['user']
print("Old workout count is " + str(workout_count_old))
print("Current number of points total is " + str(points))
print("Active week's points is currently at " + str(active_week_points))
print("Active week's bonus points is currently at " + str(active_week_bonus_points))

# 2 See if a new week reset is required

# 2.1 Set time to now and day of week to current integer day of week - Sunday = 0
now=datetime.datetime.now()
print("Today is " + str(now))
day_of_week=int(time.strftime('%u'))
print("Day of week is " + str(day_of_week))
date=time.strftime('%Y-%m-%d')
print("Date is "+date)

# 2.2 If day of week is 1 - add 1 to the week counter an reset points

if day_of_week==1 :

    # 2.2.1 Calculate what week we are in
    week=week+1
    print("We are now on week " + str(week))

    # 2.2.2 Reset active week points on a Monday (1)
    active_week_points=0
    points=0
    print("Start of New Week, active week points reset to " + str(active_week_points))

    # 2.2.3 Set new points values
    python_obj['points']=points
    python_obj['week']=week
    python_obj['workout_count']=workout_count_new
    python_obj['active_week_points']=active_week_points
    python_obj['active_week_bonus_points']=active_week_bonus_points

    # 2.2.4 Save new values to JSON
    with open("/Users/frasercampbell/Documents/VSCode/PythonScripts//HevyApi/pointsFile.json","w") as file:
        json.dump(python_obj,file)

# 3 Run if new workout count is greater than old workout count

if workout_count_new > workout_count_old:

    # 3.1 Extract latest workout details
    url_workout="https://api.hevyapp.com/v1/workouts/events?page=1&pageSize=5&since="+str(date)+"T00%3A00%3A00Z"
    print(url_workout)
    headers = {"api-key": "ee053713-685c-4faf-a748-0756a350dfb7"}
    response_workout=requests.get(url_workout, headers=headers)

    # 3.1.1 extract workout title 
    results = response_workout.json()["events"]
    if results and len(results) > 0:
        first_result = results[0]
        workout = first_result.get("workout", {})
        latest_workout_title=workout.get("title",{})
        print(latest_workout_title) 

    # 3.2 calculate if a gym visit point is due

    if workout_count_new > workout_count_old and active_week_points < 3:
        print("One more point!")
        active_week_points=active_week_points+1 
        points=points+1
    else:
        print("No more points for you!")
        active_week_points=active_week_points

    print("New points total is " + str(points))
    print("New active week points total is " + str(active_week_points))

    # 3.3 calculate if a bonus mark is due

    if "ola" and "week" and str(week) in latest_workout_title.lower():
        active_week_bonus_points=active_week_bonus_points+1
        print("New active week bonus points is "+str(active_week_bonus_points))
    else:
        print("Latest workout is not OLA compliant - no more bonus points for you!")

    # 3.4 calculate if the active_week_bonus_threshold has been met and bonus points are to be awarded
    if active_week_bonus_points == 2:
        points=points+2
        print("Congratulations! You have recieved a bonus!")
    else: 
        print("Bonus threshold has not been met.")

    # 3.5 Set new points values
    
    python_obj['points']=points
    python_obj['week']=week
    python_obj['workout_count']=workout_count_new
    python_obj['active_week_points']=active_week_points
    python_obj['active_week_bonus_points']=active_week_bonus_points

    # 3.6 Save new values to JSON
    with open("/Users/frasercampbell/Documents/VSCode/PythonScripts//HevyApi/pointsFile.json","w") as file:
        json.dump(python_obj,file)

    # 3.7 Update excel doc with points values

    # 3.7.1 Load excel file
    wb = load_workbook(filename="/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_testv2.xlsx")

    # 3.7.2 Open workbook and save new values 
    ws = wb['arc_1_'+user]
    week_cell=week+1
    for i in ['B','C','D']:
        if i=='B':
            cell=ws['B'+str(week_cell)]
            value=cell.value
            print("current total points is "+str(value))
            cell.value=points
            print("new total points is "+str(points))
        elif i=='C':
            cell=ws['C'+str(week_cell)]
            value=cell.value
            print("current active week points is "+str(value))
            cell.value=active_week_points
            print("new active week points is "+str(active_week_points))
        elif i=='D':
            cell=ws['D'+str(week_cell)]
            value=cell.value
            print("current active week bonus points is "+str(value))
            cell.value=active_week_bonus_points
            print("new active week bonus points is "+str(active_week_bonus_points))
        else:
            print("nothing is required")

    # Save the workbook
    wb.save('/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_testv2.xlsx')

else:
    print("No script run required")
