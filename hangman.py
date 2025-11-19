"""
Project: CodeAlpha_Hangman_Game
Author: Lalit Mahale
Internship: CodeAlpha Python Programming

Description:
  A beginner-friendly, text-based Hangman game. The program randomly selects
  a word from a small predefined list. The player guesses one letter at a time
  with up to 6 incorrect attempts allowed. After each guess, the program shows
  the current progress of the hidden word and remaining tries. The game ends
  when the player either guesses the word or runs out of attempts.

Key Python Concepts:
  - random
  - while loop
  - if-else
  - lists and strings
  - input()

How it works (short overview):
  1) Choose a random word from a small list.
  2) Track letters the player has guessed and how many incorrect tries remain.
  3) Prompt for a single alphabetical character each turn.
  4) Reveal correctly guessed letters in their positions; decrement tries on wrong guesses.
  5) End with a win message if all letters are revealed, otherwise a lose message.
"""

import random


def select_secret_word(word_choices):
    """Return a randomly selected word from the provided list."""
    return random.choice(word_choices)


def build_masked_word(secret_word, guessed_letters):
    """Return the masked representation of secret_word using underscores for unguessed letters."""
    return " ".join([c if c in guessed_letters else "_" for c in secret_word])


def get_valid_letter_input(already_guessed):
    """Prompt the user for a single alphabetical letter that hasn't been guessed yet."""
    while True:
        raw = input("Enter a letter: ").strip().lower()
        if len(raw) != 1 or not raw.isalpha():
            print("Please enter a single alphabetical character (a-z).")
            continue
        if raw in already_guessed:
            print("You've already guessed that letter. Try another.")
            continue
        return raw


def play_hangman():
    # Small predefined list of 5 words
    word_choices = [
        "alpha",
        "python",
        "cursor",
        "hangman",
        "intern",
    ]

    secret_word = select_secret_word(word_choices)
    guessed_letters = set()
    incorrect_guesses_remaining = 6

    print("Welcome to Hangman!")
    print("Guess the word:")
    print(build_masked_word(secret_word, guessed_letters))

    # Main game loop
    while incorrect_guesses_remaining > 0:
        guess = get_valid_letter_input(guessed_letters)
        guessed_letters.add(guess)

        if guess in secret_word:
            print("Good guess!", build_masked_word(secret_word, guessed_letters))
        else:
            incorrect_guesses_remaining -= 1
            tries_word = "try" if incorrect_guesses_remaining == 1 else "tries"
            print(
                f"Oops! That’s not in the word. You have {incorrect_guesses_remaining} {tries_word} left."
            )
            print(build_masked_word(secret_word, guessed_letters))

        # Check if player has revealed all letters
        all_revealed = all(c in guessed_letters for c in secret_word)
        if all_revealed:
            print("✅ Congratulations! You guessed the word correctly.")
            print(f"The word was: {secret_word}")
            return

    # If loop ends without return, the player ran out of tries
    print("❌ Game Over! The word was:", secret_word)


if __name__ == "__main__":
    play_hangman()


"""
Example Gameplay Output:

Welcome to Hangman!
Guess the word:
_ _ _ _ _ _
Enter a letter: a
Good guess! _ a _ _ _ a
Enter a letter: e
Oops! That’s not in the word. You have 5 tries left.
_ a _ _ _ a
Enter a letter: n
Good guess! _ a n _ _ a n
Enter a letter: g
Good guess! _ a n g _ a n
Enter a letter: m
Good guess! _ a n g m a n
Enter a letter: h
Good guess! h a n g m a n
✅ Congratulations! You guessed the word correctly.
The word was: hangman
"""


