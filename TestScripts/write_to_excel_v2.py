import json
from openpyxl import load_workbook 

# import json objects
# 1.1 - read JSON file and parse contents
with open('/Users/frasercampbell/Documents/VSCode/PythonScripts/HevyApi/pointsFile.json', 'r') as file:
    python_obj = json.load(file)

# 1.2 - extract key:value pairs
# set key:value pairs
workout_count_old=int(python_obj['workout_count'])
week=int(python_obj['week'])
points=int(python_obj['points'])
user=python_obj['user']
active_week_points=int(python_obj['active_week_points'])
active_week__bonus_points=int(python_obj['active_week__bonus_points'])

#load excel file
wb = load_workbook(filename="/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_testv2.xlsx")

#open workbook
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
        cell.value=points
        print("new active week bonus points is "+str(active_week__bonus_points))
    else:
        print("nothing is required")

# Save the workbook
wb.save('/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_test.xlsx')