"""
The rules for a new password: each rule that is broken adds one reason.
"""

MINIMUM_LENGTH = 10  # characters
DIGIT_REASON = "Add a digit."  # for a password without a digit
CAPITAL_REASON = "Add a capital letter."  # for a password without a capital letter


def get_reasons(password: str) -> list[str]:
    """
    Get the reasons against a password, an empty list when it keeps all rules.
    """
    reasons: list[str] = []
    if len(password) < MINIMUM_LENGTH:
        reasons.append(f"Use at least {MINIMUM_LENGTH} characters.")

    # count the digits and the capital letters, one character after the other
    digit_count = 0
    capital_count = 0
    for character in password:
        if character.isdigit():
            digit_count += 1
        if character.isupper():
            capital_count += 1

    # collect a reason for each broken rule, not only for the first one
    if digit_count == 0:
        reasons.append(DIGIT_REASON)
    if capital_count == 0:
        reasons.append(CAPITAL_REASON)

    # expose the reasons, a good password has none
    return reasons
