"""
Sort the files of a folder into folders by type and month.
"""

import argparse
import pathlib

import mover
import plan


def create_parser() -> argparse.ArgumentParser:
    """
    Create the parser that reads the folder and the options of the command.
    """
    parser = argparse.ArgumentParser(
        description="Sort the files of a folder by type and month.",
    )
    parser.add_argument("folder", help="the folder to sort")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="move the files, not only show the plan",
    )
    parser.add_argument(
        "--undo",
        action="store_true",
        help="move the files in the log back",
    )

    # expose the parser
    return parser


def main() -> None:
    """
    Print the plan for a folder, and move files only with --apply or --undo.
    """
    parser = create_parser()
    arguments = parser.parse_args()

    # folder must exist
    folder = pathlib.Path(arguments.folder)
    if not folder.is_dir():
        # warn the user
        warning_message = f"{folder} is not a folder"
        parser.error(warning_message)

    # undo the moves on request, the log is enough for it
    log_path = folder / plan.LOG_NAME
    if arguments.undo:
        print(f"Files back: {mover.undo(log_path)}")
        return

    # print the plan, relative_to leaves out the folder at the start
    moves = plan.create_plan(folder)
    for move in moves:
        print(f"{move.source.name:<12} -> {move.target.relative_to(folder)}")

    # moving must be asked for, it changes files
    if not arguments.apply:
        print("Nothing was moved. Add --apply to move the files.")
        return

    # move the files as planned
    mover.apply(moves=moves, log_path=log_path)


if __name__ == "__main__":
    main()
