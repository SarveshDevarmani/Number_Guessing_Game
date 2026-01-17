import random

secret_number = random.randint(1,100)

attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have chosen a number between 1 and 100.")
print("Try to guess it!")

while True:
    guess = int(input("Enter a number: "))
    attempts += 1

    if guess < secret_number:
        print("Too Low! Try again.")
    elif guess > secret_number:
        print("Too High! Try again.")
    else:
        print(f"Congratulations! You guessed the number in the {attempts} attempts.") 
        break