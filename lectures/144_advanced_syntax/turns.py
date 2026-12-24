"""
Tell who is on duty each week: the names of a team come again and again.
"""

import collections.abc

TEAM = ("Ada", "Ben", "Cleo")  # in the order of their turns
FIRST_LOOP_WEEK = 3  # the loop begins here, two names are taken before it
LAST_WEEK = 7  # the loop ends here, the names have no end


def repeat_names(names: tuple[str, ...]) -> collections.abc.Iterator[str]:
    """
    Give one name at a time and start again after the last one, without end.
    """
    # iterate without end, yield stops the function until the next name is asked for
    while True:
        for name in names:
            yield name
        print("everybody had a turn")


def main() -> None:
    """
    Print who is on duty in the first weeks.
    """
    turns = repeat_names(TEAM)

    # take two names, next runs the function up to a yield and gives its value
    print(f"week 1: {next(turns)}")
    print(f"week 2: {next(turns)}")

    # iterate over the next names, the function goes on where it has stopped
    for week, name in enumerate(turns, start=FIRST_LOOP_WEEK):
        print(f"week {week}: {name}")

        # do not proceed further after the last week, the names have no end
        if week == LAST_WEEK:
            break


if __name__ == "__main__":
    main()
