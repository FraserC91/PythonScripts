age=input("How old are you?\n")
age=int(age)
#decades=int(decades)
#years=age-(decades*10)
decades=age//10
years = age % 10
print("You are " + str(decades) + " decades and " + str(years) + " years old" )