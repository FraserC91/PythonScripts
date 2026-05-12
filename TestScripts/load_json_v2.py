import json

# read JSON file and parse contents
with open('/Users/frasercampbell/Documents/VSCode/PythonScripts/HevyApi/latest_workout_Fraser.json', 'r') as file:
    data = json.load(file)

# print(data['page'])


# Safe navigation
results = data.get("events", [])
if results and len(results) > 0:
    first_result = results[0]
    workout = first_result.get("workout", {})
    title=workout.get("title",{})
    print(title) 

week = 2

if "ola" and "week" and str(week) in title.lower():
    print("yes")

