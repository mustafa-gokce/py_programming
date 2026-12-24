"""
Turn one line of the packing list into a count and a name.
"""


def parse_item(line: str) -> tuple[int, str]:
    """
    Get the count and the name from a line such as "3 warm socks".
    A line that does not have this form raises a ValueError.
    """
    words = line.split()
    if len(words) < 2:
        raise ValueError("the line needs a count and a name")
    if not words[0].isdigit():
        raise ValueError("the count must be a number")
    name = " ".join(words[1:])
    return int(words[0]), name
