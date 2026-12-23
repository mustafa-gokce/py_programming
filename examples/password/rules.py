"""
The rules for a new password: each rule that is broken adds one reason.
"""

MINIMUM_LENGTH = 10


def find_reasons(text: str) -> list[str]:
    """
    Get the reasons against a password, an empty list when it keeps all rules.
    """
    reasons: list[str] = []
    if len(text) < MINIMUM_LENGTH:
        reasons.append(f"Use at least {MINIMUM_LENGTH} characters.")

    # count the digits and the capital letters, one character after the other
    digit_count = 0
    capital_count = 0
    for character in text:
        if character.isdigit():
            digit_count += 1
        if character.isupper():
            capital_count += 1

    # each rule is checked, so the list holds all problems and not only the first
    if digit_count == 0:
        reasons.append("Add a digit.")
    if capital_count == 0:
        reasons.append("Add a capital letter.")
    return reasons
