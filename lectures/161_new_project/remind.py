"""
Tell which chores are due, add a chore and mark one as done.
"""

import argparse
import datetime
import pathlib

import chores

CHORES_PATH = pathlib.Path("chores.json")  # in the folder of the program


def _print_due(all_chores: list[chores.Chore], today: datetime.date) -> None:
    """
    Print the name of each chore that is due on the day today.
    """
    names = [chore.name for chore in all_chores if chore.is_due(today)]
    if not names:
        print("Nothing is due.")
        return

    # iterate over the names, each one has a line of its own
    for name in names:
        print(name)


def _create_parser() -> argparse.ArgumentParser:
    """
    Create the parser with the four options of the program.
    """
    parser = argparse.ArgumentParser(description="Remind you of chores that come back.")
    parser.add_argument("--add", metavar="NAME", help="add a new chore, needs --days")
    parser.add_argument(
        "--days",
        type=int,
        help="the new chore is due again after this many days",
    )
    parser.add_argument("--done", metavar="NAME", help="mark a chore as done")
    parser.add_argument(
        "--day",
        type=datetime.date.fromisoformat,
        default=datetime.date.today(),
        help="use this day, such as 2027-05-14, instead of today",
    )

    # expose the parser
    return parser


def main() -> None:
    """
    Add a chore or mark one as done, and without these two options print what is due.
    """
    parser = _create_parser()
    arguments = parser.parse_args()
    all_chores = chores.load_chores(CHORES_PATH)

    # show what is due without --add and --done, then nothing has to be saved
    if arguments.add is None and arguments.done is None:
        _print_due(all_chores=all_chores, today=arguments.day)
        return

    # a new chore must have its days
    if arguments.add is not None:
        if arguments.days is None or arguments.days < 1:
            # warn the user
            parser.error("--add needs --days with 1 or more")

        # add the chore, its days count from the day on which it is added
        all_chores.append(
            chores.Chore(name=arguments.add, days=arguments.days, last_done=arguments.day)
        )

    # a chore that was done must be in the list
    if arguments.done is not None:
        if arguments.done not in [chore.name for chore in all_chores]:
            # warn the user
            warning_message = f"there is no chore with the name {arguments.done}"
            parser.error(warning_message)

        # mark each chore with this name
        chores.mark_done(all_chores=all_chores, name=arguments.done, day=arguments.day)

    # save all chores
    chores.save_chores(path=CHORES_PATH, all_chores=all_chores)


if __name__ == "__main__":
    main()
