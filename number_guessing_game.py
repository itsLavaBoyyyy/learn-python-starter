# Number Guessing Game
# A free sample from "Learn Python Without the Jargon" by LavaBoyyyy.
# All 10 projects solved + 3 full guides: https://itslavaboyyyy.gumroad.com

import random

secret = random.randint(1, 100)
guesses = 0

print("I'm thinking of a number between 1 and 100.")

while True:
    guess = int(input("Your guess: "))
    guesses += 1

    if guess < secret:
        print("Higher!")
    elif guess > secret:
        print("Lower!")
    else:
        print(f"You got it in {guesses} guesses!")
        break
