# Hangman Game

A text-based Hangman game written in Python. Guess the hidden word one letter at a time before you run out of attempts.

Built as **Task 1** of the CodeAlpha Python Programming Internship.

## Features

- Random word chosen from a list of 5 predefined words
- Maximum of 6 incorrect guesses
- Input validation (single letters only)
- Repeated guesses do not cost an attempt
- Option to play again

## Requirements

Python 3.6 or later. No external libraries.

## How to Run

```bash
git clone https://github.com/<your-username>/CodeAlpha_HangmanGame.git
cd CodeAlpha_HangmanGame
python hangman.py
```

## Sample Gameplay

```text
=== Welcome to Hangman ===

The word has 6 letters.

Word: _ _ _ _ _ _
Guessed letters: none
Attempts left: 6
Guess a letter: o
Correct!

Word: _ _ _ _ o _
Guessed letters: o
Attempts left: 6
```

## How It Works

1. `random.choice` picks the secret word.
2. A `while` loop runs until the word is solved or 6 wrong guesses are made.
3. `display_word` reveals the correctly guessed letters.
4. `get_guess` rejects invalid and repeated input.

## Concepts Used

`random`, `while` loops, `if-else`, strings, lists, functions

## Author

**Your Name**, Python Programming Intern at CodeAlpha
