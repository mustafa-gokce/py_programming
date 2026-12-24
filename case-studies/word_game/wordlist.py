"""
The words of the game: what a guess must look like.
"""

LETTERS_MESSAGE = "Please use letters only."  # answer to a guess with other characters


def get_problem(guess: str, length: int) -> str:
    """
    Get the message for a bad guess, or an empty string for a valid one.
    """
    if len(guess) != length:
        return f"Please type {length} letters."

    # guess must have only letters
    if not guess.isalpha():
        return LETTERS_MESSAGE

    # expose an empty string, the guess is valid
    return ""
