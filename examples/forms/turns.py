"""
Tell who is on duty each week: the names of a team come again and again.
"""

import collections.abc

TEAM = ["Ada", "Ben", "Cleo"]
LAST_WEEK = 7


def repeat_names(names: list[str]) -> collections.abc.Iterator[str]:
    """
    Give one name at a time and start again after the last one, without end.
    """
    # True stays true, but the function stops at yield until the next name is asked for
    while True:
        for name in names:
            yield name
        print("everybody had a turn")


def main() -> None:
    """
    Print who is on duty in the first weeks.
    """
    turns = repeat_names(TEAM)

    # next runs the function up to a yield and returns the value that stands there
    print(f"week 1: {next(turns)}")
    print(f"week 2: {next(turns)}")

    # the for loop asks for one name after the other and goes on where the function has stopped
    for week, name in enumerate(turns, start=3):
        print(f"week {week}: {name}")

        # the names have no end, so the loop needs its own end
        if week == LAST_WEEK:
            break


if __name__ == "__main__":
    main()
