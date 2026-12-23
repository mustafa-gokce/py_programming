"""
Draw who reviews whose work, each person reviews the next one in a random order.
"""

import random

SEED = 1  # start of the random order


def get_pairs(names: list[str]) -> list[tuple[str, str]]:
    """
    Get the pairs of reviewer and author.
    Each person reviews the next one in the list, the last one reviews the first.
    """
    # there must be two names, one person has nobody else to review
    if len(names) < 2:
        return []

    # create one pair for each name, % leads from the last index to 0
    pairs: list[tuple[str, str]] = []
    for index, reviewer in enumerate(names):
        author = names[(index + 1) % len(names)]
        pairs.append((reviewer, author))

    # expose the pairs
    return pairs


def main() -> None:
    """
    Ask for names until an empty line, then print who reviews whose work.
    """
    names: list[str] = []
    while True:
        name = input("Name (empty line to end): ")
        if not name:
            break

        # keep the name
        names.append(name)

    # shuffle the names, with the seed each run has the same order
    random.seed(SEED)
    random.shuffle(names)

    # there must be pairs, fewer than two names give none
    pairs = get_pairs(names)
    if not pairs:
        print("A review needs at least two names.")
        return

    # iterate over the pairs and show one line for each
    for reviewer, author in pairs:
        print(f"{reviewer} reviews the work of {author}")


if __name__ == "__main__":
    main()
