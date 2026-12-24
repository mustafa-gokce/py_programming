"""
The words of the game: which one is hidden, and what a guess must look like.
"""

import random

WORDS = ["lemon", "melon", "chair", "bread", "house",
         "river", "cloud", "plant", "stone", "train"]


def get_problem(guess: str, length: int) -> str:
    """
    Get the message for a bad guess, or an empty string for a valid one.
    """
    if len(guess) != length:
        return f"Please type {length} letters."
    if not guess.isalpha():
        return "Please use letters only."
    return ""


def choose_word() -> str:
    """
    Choose one of the words.
    """
    return random.choice(WORDS)
