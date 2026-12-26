import random

levels = {"1": 10, "2": 100, "3": 1000}

choice = input("Level: 1 - easy, 2 - medium, 3 - hard: ")
limit = levels.get(choice, 100)

number = random.randint(1, limit)
guess = None
attempts = 0

while guess != number:
    text = input(f"Guess a number from 1 to {limit}: ")
    if not text.isdecimal():
        print("Please enter a number!")
        continue
    guess = int(text)
    attempts += 1
    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")

print(f"You win! Attempts: {attempts}")
