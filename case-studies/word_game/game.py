"""
Word game: guess the hidden word.
"""

import marks
import wordlist

SECRET = "lemon"  # hidden word, the same in every run
MAXIMUM_GUESS_COUNT = 6  # guesses in one game


def ask_guess(length: int) -> str:
    """
    Ask until the user types a valid guess.
    """
    while True:
        guess = input("Your guess: ").strip().lower()

        # problem must be empty
        problem = wordlist.get_problem(guess=guess, length=length)
        if not problem:
            return guess

        # warn the user, the loop asks again
        print(problem)


def play(secret: str) -> int:
    """
    Play one game and get the number of guesses, or 0 when the word is not found.
    """
    for number in range(1, MAXIMUM_GUESS_COUNT + 1):
        guess = ask_guess(len(secret))
        print(f"Marks:      {marks.get_marks(secret=secret, guess=guess)}")

        # check the guess, the hidden word ends the game
        if guess == secret:
            print(f"Right! Guesses: {number}")
            return number

    # notify the user, no guess is left
    print(f"The word was {secret}.")

    # expose 0, the game is lost
    return 0


def main() -> None:
    """
    Play one game with a fixed hidden word.
    """
    # play one game, its number of guesses is not kept
    _ = play(SECRET)


if __name__ == "__main__":
    main()
