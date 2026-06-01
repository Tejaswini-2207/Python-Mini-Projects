import random
number = random.randint(1,100)
guess = None
attempts = 0

print("welcome to Number Guessing Game1")

while guess != number:
    guess = int(input("Guess the Number (1-100):"))
    attempts += 1
    
    if guess > number:
        print("Too High!")
    elif guess < number:
        print("Too Low!")
    else:
        print("Congratulations! You Won")
        print("Total Attempts:",attempts)
        