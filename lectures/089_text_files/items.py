"""
Turn one line of the packing list into a count and a name.
"""

COUNT_MESSAGE = "the count must be a number"  # for a line such as "three socks"


def parse_item(line: str) -> tuple[int, str]:
    """
    Parse a line such as "3 warm socks" into its count and its name.
    A line that does not have this form raises a ValueError.
    """
    words = line.split()
    if len(words) < 2:
        raise ValueError("the line needs a count and a name")

    # count must be a number
    if not words[0].isdigit():
        raise ValueError(COUNT_MESSAGE)

    # join the other words, a name may have several
    name = " ".join(words[1:])

    # expose the count and the name
    return int(words[0]), name
