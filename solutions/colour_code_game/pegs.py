"""
The rules of the colour code game: choose a code, validate a guess and count its score.
"""

import random

import settings


def choose_code() -> list[str]:
    """
    Choose the colours of a code, one colour can come more than once.
    """
    code: list[str] = []
    for _ in range(settings.CODE_LENGTH):
        code.append(random.choice(settings.COLOURS))

    # expose the code
    return code


def get_problem(guess: list[str]) -> str:
    """
    Get the message for a bad guess, or an empty string for a valid one.
    """
    if len(guess) != settings.CODE_LENGTH:
        return f"Please type {settings.CODE_LENGTH} colours."

    # every colour must be known
    for colour in guess:
        if colour not in settings.COLOURS:
            return f"Unknown colour: {colour}"

    # expose an empty string, the guess is valid
    return ""


def get_score(secret: list[str], guess: list[str]) -> tuple[int, int]:
    """
    Get the number of colours in the right position and in another position.
    """
    right_count = 0
    secret_left: list[str] = []
    guess_left: list[str] = []

    # count the right positions and collect the colours left over
    for place, colour in enumerate(guess):
        if colour == secret[place]:
            right_count += 1
        else:
            secret_left.append(secret[place])
            guess_left.append(colour)

    # count the other positions, each colour left over counts once
    other_count = 0
    for colour in guess_left:
        if colour in secret_left:
            other_count += 1
            secret_left.remove(colour)

    # expose both counts
    return right_count, other_count
