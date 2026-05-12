import json

# read JSON file and parse contents
with open('/Users/frasercampbell/Documents/VSCode/PythonScripts/HevyApi/pointsFile.json', 'r') as file:
    python_obj = json.load(file)
    
print(python_obj)  

# extract key value pairs
resp=json.loads(python_obj)

print(resp['workout_count'])

