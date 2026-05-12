import random

#for i in range(11) :
    #roll = random.randint(1,6)
    #print("The computer rolled a " + str(roll))

roll = random.randint(1,6)
guess = int(input("Guess the dixe roll:\n"))
if guess == roll:
    print("Correct! The computer rolled a " + str(roll))
else:
    print("Wrong! The computer rolled a " + str(roll))
