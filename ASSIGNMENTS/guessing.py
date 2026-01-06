import random

print("=== Number Guessing Game ===")
print("I'm thinking of a number between 1 and 100.")

best_score = None  # lowest number of guesses so far

while True:
    secret = random.randint(1, 100)
    attempts = 0

    while True:
        guess = input("Your guess: ")
        if not guess.isdigit():
            print("Please type a whole number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You needed {attempts} guesses.")
            if best_score is None or attempts < best_score:
                best_score = attempts
                print(f"New best score: {best_score} guesses!")
            break   # exit inner loop – round finished

    play_again = input("Play again? (y/n): ").strip().lower()
    if play_again != 'y':
        print("Thanks for playing!")
        break
