"""
Sort the files of a folder into folders by type and month.
"""

import argparse
import pathlib

import mover
import plan


def main() -> None:
    """
    Print the plan for the folder that the command names, and move files only with --apply or --undo.
    """
    parser = argparse.ArgumentParser(description="Sort the files of a folder by type and month.")
    parser.add_argument("folder", help="the folder to sort")
    parser.add_argument("--apply", action="store_true", help="move the files, not only show the plan")
    parser.add_argument("--undo", action="store_true", help="move the files in the log back")
    arguments = parser.parse_args()
    folder = pathlib.Path(arguments.folder)
    if not folder.is_dir():
        parser.error(f"{folder} is no folder")

    # undo needs no plan, it reads the log
    log_path = folder / plan.LOG_NAME
    if arguments.undo:
        print(f"Files back: {mover.undo(log_path)}")
        return

    # relative_to leaves out the folder at the start of the target
    moves = plan.make_plan(folder)
    for move in moves:
        print(f"{move.source.name:<12} -> {move.target.relative_to(folder)}")

    # moving changes files, so it has to be asked for
    if not arguments.apply:
        print("Nothing was moved. Add --apply to move the files.")
        return
    mover.apply(moves=moves, log_path=log_path)


if __name__ == "__main__":
    main()
