"""
Mark the letters of a guess: + right position, ? other position, . not in the word.
"""


def get_marks(secret: str, guess: str) -> str:
    """
    Get one mark for each letter of the guess.
    """
    marks = ""
    for place, letter in enumerate(guess):
        if letter == secret[place]:
            marks += "+"
        elif letter in secret:
            marks += "?"
        else:
            marks += "."
    return marks
