import time
import datetime
import pandas as pd

# set time to now and day of week to current integer day of week - Sunday = 0

now=datetime.datetime.now()
print(str(now))
day_of_week=time.strftime('%u')
print(day_of_week)

with open('timetrial.txt','r') as infile:
    points=infile

#with open("timetrial.txt","w") as f:
#          f.write(day_of_week)

print(points)
