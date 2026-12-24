"""
Colour code game: guess the hidden code of four colours.
"""

import pegs
import settings


def ask_guess() -> list[str]:
    """
    Ask until the user types a valid guess.
    """
    while True:
        guess = input("Your guess: ").lower().split()

        # problem must be empty
        problem = pegs.get_problem(guess)
        if not problem:
            return guess

        # warn the user, the loop asks again
        print(problem)


def play(secret: list[str]) -> int:
    """
    Play one game and get the number of guesses, or 0 when the code is not found.
    """
    for number in range(1, settings.MAXIMUM_GUESS_COUNT + 1):
        right_count, other_count = pegs.get_score(secret=secret, guess=ask_guess())
        print(f"Right position: {right_count}, other position: {other_count}")

        # check the score, the complete code ends the game
        if right_count == settings.CODE_LENGTH:
            print(f"Right! Guesses: {number}")
            return number

    # notify the user, no guess is left
    print(f"The code was {' '.join(secret)}.")

    # expose 0, the game is lost
    return 0


def main() -> None:
    """
    Play one game with a random code.
    """
    print(f"Colours: {', '.join(settings.COLOURS)}")

    # play one game, its number of guesses is not kept
    _ = play(pegs.choose_code())


if __name__ == "__main__":
    main()
