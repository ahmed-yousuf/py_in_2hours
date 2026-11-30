# ==========================================================
# Lesson 14: Mini Project - Guess the Number
# ==========================================================
# The computer picks a secret number. You try to guess it.
# After each guess it tells you "too high" or "too low".
#
# Uses everything we learned:
#   variables, input, type conversion, conditions, loops,
#   break/continue, functions - and the random module.
#
# How to run this file (it is interactive):
#     python3 14_mini_project_guess_the_number.py
# ==========================================================

import random       # built-in module for random numbers


def choose_level():
    """Ask the player for a level and return (max_number, max_attempts)."""
    print("Choose a level:")
    print("  1. Easy   (1-10,  5 attempts)")
    print("  2. Medium (1-50,  7 attempts)")
    print("  3. Hard   (1-100, 7 attempts)")

    while True:
        level = input("Level (1/2/3): ").strip()
        if level == "1":
            return 10, 5
        elif level == "2":
            return 50, 7
        elif level == "3":
            return 100, 7
        print("Please type 1, 2 or 3.")


def get_guess(max_number):
    """Keep asking until the player types a valid whole number."""
    while True:
        text = input(f"Your guess (1-{max_number}): ").strip()
        if not text.isdigit():          # only digits allowed
            print("That's not a number, try again.")
            continue
        guess = int(text)
        if 1 <= guess <= max_number:
            return guess
        print(f"Out of range! Choose between 1 and {max_number}.")


def play_round():
    """Play one game. Return True if the player won."""
    max_number, max_attempts = choose_level()
    secret = random.randint(1, max_number)     # random number including both ends
    print(f"\nI'm thinking of a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts. Good luck!\n")

    for attempt in range(1, max_attempts + 1):
        guess = get_guess(max_number)

        if guess == secret:
            print(f"🎉 Correct! The number was {secret}.")
            print(f"You got it in {attempt} attempt(s).")
            return True
        elif guess < secret:
            print("Too low ⬆️")
        else:
            print("Too high ⬇️")

        attempts_left = max_attempts - attempt
        if attempts_left > 0:
            print(f"Attempts left: {attempts_left}\n")

    print(f"😢 Out of attempts! The number was {secret}.")
    return False


def main():
    print("=" * 35)
    print("     Welcome to Guess the Number!")
    print("=" * 35)

    wins = 0
    games = 0

    while True:
        games += 1
        if play_round():
            wins += 1

        print(f"\nScore: {wins} win(s) out of {games} game(s)")
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! 👋")
            break
        print()


# Run main() only when this file is run directly
if __name__ == "__main__":
    main()


# ==========================================================
# Challenges - improve the game!
# 1. Add a "Custom" level where the player picks the range.
# 2. Give a hint: "very close!" if the guess is within 3.
# 3. Keep a list of all guesses and print it at the end.
# 4. Reverse it: YOU pick a number and the computer guesses it.
# ==========================================================
