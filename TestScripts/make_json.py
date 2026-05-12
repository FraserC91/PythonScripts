import json

# Create JSON object

data={}
data['points']='0'
data['user']='Fraser'
data['week']='1'
data['workout_count']='0'
data['active_week_points']='1'
data['active_week__bonus_points']='0'
json_data=json.dumps(data)

print(json_data)

# write to file

with open("/Users/frasercampbell/Documents/VSCode/PythonScripts//HevyApi/pointsFile3.json","w") as file:
        json.dump(json_data,file)