"""
Mark the letters of a guess: + right position, ? other position, . not in the word.
"""

MARK_RIGHT = "+"  # right letter in the right position
MARK_OTHER = "?"  # letter of the word in another position
MARK_MISSING = "."  # letter not in the word


def get_marks(secret: str, guess: str) -> str:
    """
    Get one mark for each letter of the guess.
    """
    marks = ""
    for place, letter in enumerate(guess):
        if letter == secret[place]:
            marks += MARK_RIGHT
        elif letter in secret:
            marks += MARK_OTHER
        else:
            marks += MARK_MISSING

    # expose the marks
    return marks
