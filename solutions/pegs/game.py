"""
Colour code game: guess the hidden code of four colours.
"""

import pegs

MAXIMUM_GUESSES = 10


def ask_guess() -> list[str]:
    """
    Ask until the user types a valid guess.
    """
    while True:
        guess = input("Your guess: ").lower().split()
        problem = pegs.get_problem(guess)
        if not problem:
            return guess
        print(problem)


def play(secret: list[str]) -> int:
    """
    Play one game and get the number of guesses, or 0 when the code is not found.
    """
    for number in range(1, MAXIMUM_GUESSES + 1):
        right, other = pegs.get_score(secret=secret, guess=ask_guess())
        print(f"Right position: {right}, other position: {other}")
        if right == pegs.CODE_LENGTH:
            print(f"Right! Guesses: {number}")
            return number
    print(f"The code was {' '.join(secret)}.")
    return 0


def main() -> None:
    """
    Play one game with a random code.
    """
    print(f"Colours: {', '.join(pegs.COLOURS)}")
    play(pegs.choose_code())


if __name__ == "__main__":
    main()
