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
    marks = [MARK_MISSING] * len(guess)
    letters_left: list[str] = []

    # mark the right positions and collect the letters left over
    for place, letter in enumerate(guess):
        if letter == secret[place]:
            marks[place] = MARK_RIGHT
        else:
            letters_left.append(secret[place])

    # mark the other positions, each letter left over counts once
    for place, letter in enumerate(guess):
        if marks[place] != MARK_RIGHT and letter in letters_left:
            marks[place] = MARK_OTHER
            letters_left.remove(letter)

    # expose the marks as one string
    return "".join(marks)
