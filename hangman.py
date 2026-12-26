"""Console-based Hangman game (CodeAlpha Python Internship - Task 1)."""

import random

WORDS = ["python", "developer", "keyboard", "variable", "function"]
MAX_INCORRECT_GUESSES = 6


def display_word(word, guessed_letters):
    """Return the word with unguessed letters shown as underscores."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def get_guess(guessed_letters):
    """Prompt until the player enters a new, single letter from a to z."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not ("a" <= guess <= "z"):
            print("Please enter a single letter (a-z).")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.")
        else:
            return guess


def play_round():
    """Play one round of Hangman."""
    word = random.choice(WORDS)
    guessed_letters = []
    incorrect_guesses = 0

    print(f"\nThe word has {len(word)} letters.")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        print(f"\nWord: {display_word(word, guessed_letters)}")
        print(f"Guessed letters: {', '.join(guessed_letters) or 'none'}")
        print(f"Attempts left: {MAX_INCORRECT_GUESSES - incorrect_guesses}")

        guess = get_guess(guessed_letters)
        guessed_letters.append(guess)

        if guess in word:
            print("Correct!")
            if all(letter in guessed_letters for letter in word):
                print(f"\nYou won! The word was '{word}'.")
                return
        else:
            incorrect_guesses += 1
            print("Wrong guess.")

    print(f"\nGame over! The word was '{word}'.")


def main():
    """Run the game until the player chooses to stop."""
    print("=== Welcome to Hangman ===")
    try:
        while True:
            play_round()
            if input("\nPlay again? (y/n): ").strip().lower() != "y":
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
