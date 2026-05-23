attempts = 0
max_attempts = 5
print("***************Welcome to the Number Guessing Game!***************")
print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts.")

while attempts < max_attempts:
    guess = int(input("Take a guess: "))
    attempts += 1

    if guess == secret_number:
        print(f"Awesome! You guessed the number in {attempts} attempts!")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    if attempts == max_attempts:
        print(f"\nGame over! You've run out of attempts. The number was {secret_number}.")