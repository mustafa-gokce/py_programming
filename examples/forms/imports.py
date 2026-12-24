"""
Show three forms of import: the two that other programs use, each beside the long one.
"""

import collections
import json
import json as j
from collections import Counter


def main() -> None:
    """
    Print a list of log levels and the count of each level, both times with the long name first.
    """
    levels = ["error", "info", "error"]
    with open("levels.json", "w", encoding="utf-8") as file:
        json.dump(levels, file)

    # j is a second name for the module json
    with open("levels.json", encoding="utf-8") as file:
        print(json.load(file))
    with open("levels.json", encoding="utf-8") as file:
        print(j.load(file))

    # Counter counts how often each value is in the list
    print(collections.Counter(levels))
    print(Counter(levels))


if __name__ == "__main__":
    main()
