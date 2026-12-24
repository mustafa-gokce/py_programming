"""
The words of the game: which one is hidden, and what a guess must look like.
"""

import random

import settings


def get_problem(guess: str, length: int) -> str:
    """
    Get the message for a bad guess, or an empty string for a valid one.
    """
    if len(guess) != length:
        return f"Please type {length} letters."

    # guess must have only letters
    if not guess.isalpha():
        return settings.LETTERS_MESSAGE

    # expose an empty string, the guess is valid
    return ""


def choose_word() -> str:
    """
    Choose one of the words.
    """
    return random.choice(settings.WORDS)
