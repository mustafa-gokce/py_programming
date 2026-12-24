"""
The words of the game: which one is hidden, and what a guess must look like.
"""

import pathlib
import random

WORD_FILE = pathlib.Path("words.txt")
WORD_LENGTH = 5


def get_problem(guess: str, length: int) -> str:
    """
    Get the message for a bad guess, or an empty string for a valid one.
    """
    if len(guess) != length:
        return f"Please type {length} letters."
    if not guess.isalpha():
        return "Please use letters only."
    return ""


def load_words(path: pathlib.Path) -> list[str]:
    """
    Get the words of the right length from a file with one word on each line.
    A file without such a word raises a ValueError.
    """
    words: list[str] = []
    with open(path, encoding="utf-8") as file:
        # the check of a guess also refuses an empty line
        for line in file:
            word = line.strip().lower()
            if not get_problem(guess=word, length=WORD_LENGTH):
                words.append(word)
    if not words:
        raise ValueError(f"no word of {WORD_LENGTH} letters in {path}")
    return words


def choose_word() -> str:
    """
    Choose one of the words in the file.
    """
    return random.choice(load_words(WORD_FILE))
