"""
Draw who reviews whose work: the names are put in random order, and each person reviews the next one.
"""

import random


def get_pairs(names: list[str]) -> list[tuple[str, str]]:
    """
    Get the pairs of reviewer and author: each person reviews the next one in the list, the last one the first.
    """
    # one person has nobody else to review
    if len(names) < 2:
        return []

    # % gives 0 after the last index, so the last person reviews the first one
    pairs: list[tuple[str, str]] = []
    for index, reviewer in enumerate(names):
        author = names[(index + 1) % len(names)]
        pairs.append((reviewer, author))
    return pairs


def main() -> None:
    """
    Ask for names until an empty line, put them in random order and print who reviews whose work.
    """
    names: list[str] = []
    while True:
        name = input("Name (empty line to end): ")
        if name == "":
            break
        names.append(name)

    # the same seed gives the same order in every run, without this line the order changes
    random.seed(1)
    random.shuffle(names)

    # no pairs means that there are fewer than two names
    pairs = get_pairs(names)
    if not pairs:
        print("A review needs at least two names.")
        return

    # one line for each pair
    for reviewer, author in pairs:
        print(f"{reviewer} reviews the work of {author}")


if __name__ == "__main__":
    main()
