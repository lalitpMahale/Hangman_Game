# CodeAlpha_Hangman_Game

A beginner-friendly, text-based Hangman game for the CodeAlpha Python Programming Internship.

## How to Run

1. Ensure you have Python 3 installed.
2. Open a terminal in this folder `CodeAlpha_Hangman_Game/`.
3. Run:

```bash
python hangman.py
```

On some systems you may need:

```bash
python3 hangman.py
```

## Game Rules
- The game randomly selects a word from a small list of 5 predefined words.
- You guess one letter per turn.
- You have a maximum of 6 incorrect guesses.
- After each guess, the game shows your progress (e.g., `_ a _ _ a _`).
- The game ends when you reveal all letters (win) or run out of tries (lose).

## Logic Overview
1. Choose a random word from a list using `random.choice`.
2. Maintain a set of `guessed_letters` and a counter for `incorrect_guesses_remaining`.
3. Each turn:
   - Prompt for a single alphabetical character not guessed before.
   - If the letter is in the secret word, reveal all its positions.
   - Otherwise, reduce remaining tries by one.
4. If all letters are revealed, display a win message; if tries reach zero, display a lose message.

## Files
- `hangman.py`: Main game implementation with comments and example transcript in a docstring.
- `output_example.txt`: A plain text sample of a typical game session.

## Author
- Project: CodeAlpha_Hangman_Game
- Author: Lalit Mahale
- Internship: CodeAlpha Python Programming
