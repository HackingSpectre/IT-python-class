import random

def guessing_game():
    number_to_guess = random.randint(1, 10) 
    attempts = 0

    print(" thinking of a number between 1 and 10. Can you guess it?")

    while True:
        guess = input("Enter your guess: ")

        guess = int(guess)
        attempts += 1

        if guess == number_to_guess:
            print(f"Congratulations! You guessed it in {attempts} tries.")
            break
        elif guess < number_to_guess:
            print("Too low, try again.")
        else:
            print("Too high, try again.")

guessing_game()
