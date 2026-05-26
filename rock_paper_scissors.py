# Rock Paper Scissors
# A free sample from "Learn Python Without the Jargon" by LavaBoyyyy.
# All 10 projects solved + 3 full guides: https://itslavaboyyyy.gumroad.com

import random

options = ["rock", "paper", "scissors"]
computer = random.choice(options)
player = input("rock, paper, or scissors? ").lower()

print(f"Computer chose {computer}.")

if player == computer:
    print("It's a tie!")
elif (player == "rock" and computer == "scissors") or \
     (player == "paper" and computer == "rock") or \
     (player == "scissors" and computer == "paper"):
    print("You win!")
else:
    print("You lose!")
