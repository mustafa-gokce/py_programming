"""
The rules of the colour code game: choose a code, validate a guess and count its score.
"""

import random

COLOURS = ["red", "green", "blue", "yellow", "white", "black"]
CODE_LENGTH = 4


def choose_code() -> list[str]:
    """
    Choose the colours of a code, one colour can come more than once.
    """
    code: list[str] = []
    for number in range(CODE_LENGTH):
        code.append(random.choice(COLOURS))
    return code


def get_problem(guess: list[str]) -> str:
    """
    Get the message for a bad guess, or an empty string for a valid one.
    """
    if len(guess) != CODE_LENGTH:
        return f"Please type {CODE_LENGTH} colours."
    for colour in guess:
        if colour not in COLOURS:
            return f"Unknown colour: {colour}"
    return ""


def get_score(secret: list[str], guess: list[str]) -> tuple[int, int]:
    """
    Count the colours in the right position, and the colours of the code in another position.
    """
    right = 0
    secret_left: list[str] = []
    guess_left: list[str] = []

    # first the right positions, and collect the colours that are left on both sides
    for place, colour in enumerate(guess):
        if colour == secret[place]:
            right += 1
        else:
            secret_left.append(secret[place])
            guess_left.append(colour)

    # then the other positions: each colour that is left counts once
    other = 0
    for colour in guess_left:
        if colour in secret_left:
            other += 1
            secret_left.remove(colour)
    return right, other
