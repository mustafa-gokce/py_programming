"""
Write a number from 1 to 39 as a Roman numeral.
"""


def get_roman(number: int) -> str:
    """
    Get the Roman numeral for a number from 1 to 39.
    """
    # one X for each ten
    numeral = ""
    while number >= 10:
        numeral += "X"
        number -= 10

    # nine is one before ten
    if number == 9:
        return numeral + "IX"

    # one V for five
    if number >= 5:
        numeral += "V"
        number -= 5

    # four is one before five
    if number == 4:
        return numeral + "IV"

    # one I for each one that is left
    while number > 0:
        numeral += "I"
        number -= 1
    return numeral
