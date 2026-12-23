"""
Write a number from 1 to 39 as a Roman numeral.
"""


def get_roman(number: int) -> str:
    """
    Get the Roman numeral for a number from 1 to 39, 40 would need the letter L.
    """
    # add one X for each ten, rest is what is still to be written
    numeral = ""
    rest = number
    while rest >= 10:
        numeral += "X"
        rest -= 10

    # write nine as one before ten, nothing is left after it
    if rest == 9:
        return numeral + "IX"

    # add one V for five
    if rest >= 5:
        numeral += "V"
        rest -= 5

    # write four as one before five, nothing is left after it
    if rest == 4:
        return numeral + "IV"

    # add one I for each one that is left
    while rest > 0:
        numeral += "I"
        rest -= 1

    # expose the numeral
    return numeral
