import random

user = input("Enter rock, paper or scissors: ")
computer = random.choice(["rock", "paper", "scissors"])
print("Computer chose:", computer)

if user == computer:
    print("Tie")
elif (user == "rock" and computer == "scissors") or (user == "paper" and computer == "rock") or (user == "scissors" and computer == "paper"):
    print("You win")
else:
    print("You lose")