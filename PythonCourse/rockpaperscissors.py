import random

# Computer choice
computer_choice = random.choice(["Rock","Paper","Scissors"])
#print('Computer choice:', computer_choice)

# User choice
user_choice = input("Rock/Paper/Scissors Go!\n")

# Logic
if computer_choice == user_choice:
    print("TIE")
elif user_choice == "Rock" and computer_choice == "Scissors":
    print("You win!")
elif user_choice == "Paper" and computer_choice == "Rock":
    print("You win!")
elif user_choice == "Scissors" and computer_choice == "Paper":
    print("You win!")
else: 
    print("You lose!")