'''Number Guessing Game
Random number + hints + attempts tracking'''
import random

print("Welcome to Number Guessing Game")

b = random.randint(1, 10)
attempts = 0
max_attempts = 5

while attempts < max_attempts:
    a = int(input("Enter your guess (1 to 10): "))
    attempts += 1

    if a < b:
        print("Too low")
    elif a > b:
        print("Too high")
    else:
        print(f"You Won in {attempts} attempts!")
        break
else:
    print(f"Game Over! The number was {b}")
