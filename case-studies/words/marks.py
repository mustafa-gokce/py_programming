"""
Mark the letters of a guess: + right position, ? other position, . not in the word.
"""


def get_marks(secret: str, guess: str) -> str:
    """
    Get one mark for each letter of the guess.
    """
    marks = ["."] * len(guess)
    left: list[str] = []

    # first the right positions, and collect the letters of the word that are left
    for place, letter in enumerate(guess):
        if letter == secret[place]:
            marks[place] = "+"
        else:
            left.append(secret[place])

    # then the other positions: each letter that is left counts once
    for place, letter in enumerate(guess):
        if marks[place] != "+" and letter in left:
            marks[place] = "?"
            left.remove(letter)
    return "".join(marks)
