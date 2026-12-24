"""
Tell which chores are due, add a chore and mark one as done.
"""

import argparse
import datetime
import pathlib

import chores

CHORES_PATH = pathlib.Path("chores.json")


def print_due(all_chores: list[chores.Chore], today: datetime.date) -> None:
    """
    Print the name of each chore that is due on the day today.
    """
    names = [chore.name for chore in all_chores if chore.is_due(today)]
    if not names:
        print("Nothing is due.")
    for name in names:
        print(name)


def main() -> None:
    """
    Add a chore or mark one as done, and without these two options print what is due.
    """
    parser = argparse.ArgumentParser(description="Remind you of chores that come back.")
    parser.add_argument("--add", metavar="NAME", help="add a new chore, needs --days")
    parser.add_argument("--days", type=int, help="the new chore is due again after this many days")
    parser.add_argument("--done", metavar="NAME", help="mark a chore as done")
    parser.add_argument("--day", type=datetime.date.fromisoformat, default=datetime.date.today(), help="default: today")
    arguments = parser.parse_args()
    all_chores = chores.load_chores(CHORES_PATH)

    # without --add and --done nothing changes, so nothing is saved
    if arguments.add is None and arguments.done is None:
        print_due(all_chores=all_chores, today=arguments.day)
        return

    # the days of a new chore count from the day when it is added
    if arguments.add is not None:
        if arguments.days is None or arguments.days < 1:
            parser.error("--add needs --days with 1 or more")
        all_chores.append(chores.Chore(name=arguments.add, days=arguments.days, last_done=arguments.day))

    # a mistake in the name must not pass without a message
    if arguments.done is not None:
        if arguments.done not in [chore.name for chore in all_chores]:
            parser.error(f"there is no chore with the name {arguments.done}")
        for chore in all_chores:
            if chore.name == arguments.done:
                chore.last_done = arguments.day
    chores.save_chores(path=CHORES_PATH, all_chores=all_chores)


if __name__ == "__main__":
    main()
