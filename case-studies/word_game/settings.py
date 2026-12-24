"""
The values of the word game that somebody may want to change.
"""

import pathlib

MAXIMUM_GUESS_COUNT = 6  # guesses in one game
LETTERS_MESSAGE = "Please use letters only."  # answer to a guess with other characters
RESULTS_FILE = pathlib.Path("results.json")  # one number for each game
WORD_FILE = pathlib.Path("words.txt")  # one word on each line
WORD_LENGTH = 5  # letters, other words are left out
