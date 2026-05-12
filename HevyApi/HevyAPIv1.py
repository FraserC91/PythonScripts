import requests
import pandas as pd 

# Call the API
#api_key="ee053713-685c-4faf-a748-0756a350dfb7"
url="https://api.hevyapp.com/v1/workouts/count"
headers = {"Authoriztion": "Bearer ee053713-685c-4faf-a748-0756a350dfb7"}
response=requests.get(url, headers=headers)

# Step 2 - parse JSON response
data = response.json()

# Step 3 - convert to DataFrame
df = pd.Dataframe(data)

# Step 4 - write to 
excel_file="test_output.xlsx"
df.to_excel(excel_file, index=False)
print(f"Data written to {excel_file}")

# End