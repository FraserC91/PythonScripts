import json
from openpyxl import load_workbook 

# 1.2 - extract key:value pairs
# set key:value pairs
week=3
points=5
users=["Fraser","David","Craig"]
active_week_points=3
active_week_bonus_points=2

#load excel file
wb = load_workbook(filename="/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_testv2.xlsx")

for user in users:
    ws = wb['arc_1_'+user]
    week_cell=week+1
    
    # Column B - total points
    cell=ws['B'+str(week_cell)]
    print(f"{user} - current total points is {cell.value}")
    cell.value=points
    print(f"{user} - new total points is {points}")
    
    # Column C - active week points
    cell=ws['C'+str(week_cell)]
    print(f"{user} - current active week points is {cell.value}")
    cell.value=active_week_points
    print(f"{user} - new active week points is {active_week_points}")
    
    # Column D - active week bonus points
    cell=ws['D'+str(week_cell)]
    print(f"{user} - current active week bonus points is {cell.value}")
    cell.value=active_week_bonus_points  # Fixed!
    print(f"{user} - new active week bonus points is {active_week_bonus_points}")

# Save ONCE after all modifications
wb.save('/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_testv2.xlsx')