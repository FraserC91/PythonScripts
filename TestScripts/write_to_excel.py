import json
from openpyxl import load_workbook 

#load excel file
wb = load_workbook(filename="/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_test.xlsx")

#open workbook
ws = wb['arc_1_Craig']

# Access a specific cell - Method 1: Using bracket notation
cell = ws['B2']

# Read the cell value
value = cell.value
print(value)

# Write to the cell
cell.value = 3

# Save the workbook
wb.save('/Users/frasercampbell/Documents/WeightLifting/OLA_Tracker_test.xlsx')