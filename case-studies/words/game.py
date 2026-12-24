"""
Word game: guess the hidden word.
"""

import marks
import wordlist

MAXIMUM_GUESSES = 6


def ask_guess(length: int) -> str:
    """
    Ask until the user types a valid guess.
    """
    while True:
        guess = input("Your guess: ").strip().lower()
        problem = wordlist.get_problem(guess=guess, length=length)
        if not problem:
            return guess
        print(problem)


def play(secret: str) -> int:
    """
    Play one game and get the number of guesses, or 0 when the word is not found.
    """
    for number in range(1, MAXIMUM_GUESSES + 1):
        guess = ask_guess(len(secret))
        print(f"Marks:      {marks.get_marks(secret=secret, guess=guess)}")
        if guess == secret:
            print(f"Right! Guesses: {number}")
            return number
    print(f"The word was {secret}.")
    return 0


def main() -> None:
    """
    Play one game with a random hidden word.
    """
    play(wordlist.choose_word())


if __name__ == "__main__":
    main()
