"""
Show three forms of import: the two that other programs use, each beside the long one.
"""

import collections
import json
import json as j
from collections import Counter

LEVELS = ("error", "info", "error")  # log levels of three messages
LEVELS_FILE = "levels.json"  # stands in the folder of the program


def main() -> None:
    """
    Print the log levels and the count of each level, both times with the long name first.
    """
    with open(LEVELS_FILE, "w", encoding="utf-8") as file:
        json.dump(LEVELS, file)

    # load the levels with both names, j is a second one for the module json
    with open(LEVELS_FILE, encoding="utf-8") as file:
        print(json.load(file))
    with open(LEVELS_FILE, encoding="utf-8") as file:
        print(j.load(file))

    # count how often each level is there, both names lead to the same class
    print(collections.Counter(LEVELS))
    print(Counter(LEVELS))


if __name__ == "__main__":
    main()
