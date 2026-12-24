"""
The words of the game: what a guess must look like.
"""


def get_problem(guess: str, length: int) -> str:
    """
    Get the message for a bad guess, or an empty string for a valid one.
    """
    if len(guess) != length:
        return f"Please type {length} letters."
    if not guess.isalpha():
        return "Please use letters only."
    return ""
