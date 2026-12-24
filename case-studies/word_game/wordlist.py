"""
The words of the game: which one is hidden, and what a guess must look like.
"""

import pathlib
import random

import settings

WORD_FILE = pathlib.Path("words.txt")  # one word on each line
WORD_LENGTH = 5  # letters, other words are left out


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


def load_words(path: pathlib.Path) -> list[str]:
    """
    Load the words of the right length from a file with one word on each line.
    A file without such a word raises a ValueError.
    """
    words: list[str] = []
    with open(path, encoding="utf-8") as file:
        # iterate over the lines, an empty one is a bad guess too
        for line in file:
            word = line.strip().lower()
            if not get_problem(guess=word, length=WORD_LENGTH):
                words.append(word)

    # there must be a word
    if not words:
        warning_message = f"no word of {WORD_LENGTH} letters in {path}"
        raise ValueError(warning_message)

    # expose the words
    return words


def choose_word() -> str:
    """
    Choose one of the words in the file.
    """
    return random.choice(load_words(WORD_FILE))
