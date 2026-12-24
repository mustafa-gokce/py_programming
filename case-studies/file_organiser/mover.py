"""
Move the files of a plan and bring them back, and never write over one.
"""

import json
import pathlib

import plan


def get_free_path(target: pathlib.Path) -> pathlib.Path:
    """
    Get a path that no file has yet, such as beach.jpg, beach-2.jpg or beach-3.jpg.
    """
    path = target
    number = 2
    while path.exists():
        path = target.parent / f"{target.stem}-{number}{target.suffix}"
        number += 1

    # expose the free path
    return path


def load_log(log_path: pathlib.Path) -> list[list[str]]:
    """
    Load the moves of the log file, or an empty list when there is no log yet.
    """
    if not log_path.is_file():
        return []

    # expose the moves of the file
    with open(log_path, encoding="utf-8") as file:
        return json.load(file)


def save_log(log_path: pathlib.Path, log: list[list[str]]) -> None:
    """
    Save the moves in the log file, each one as the old and the new path.
    """
    with open(log_path, "w", encoding="utf-8") as file:
        json.dump(log, file)


def apply(moves: list[plan.Move], log_path: pathlib.Path) -> None:
    """
    Create the folders of the plan, move each file there and write the move into the log.
    """
    folder = log_path.parent
    log = load_log(log_path)
    for move in moves:
        # create the folder, parents=True also creates the one above
        move.target.parent.mkdir(parents=True, exist_ok=True)

        # move the file, a taken name gets a number
        target = get_free_path(move.target)
        move.source.rename(target)

        # save the log after each move, a later error then loses nothing
        paths = [str(move.source.relative_to(folder)), str(target.relative_to(folder))]
        log.append(paths)
        save_log(log_path=log_path, log=log)


def undo(log_path: pathlib.Path) -> int:
    """
    Move the files of the log back, empty the log and get the number of moved files.
    """
    if not log_path.is_file():
        return 0

    # read the moves of the log
    log = load_log(log_path)

    # iterate over the moves, their paths start at the folder of the log
    folder = log_path.parent
    back_count = 0
    for source, target in log:
        # the file must still be there, or it is left out
        path = folder / target
        if not path.is_file():
            continue

        # move the file back, a new file may have the old name
        path.rename(get_free_path(folder / source))
        back_count += 1

    # clear the log, no move is undone twice
    save_log(log_path=log_path, log=[])

    # expose the number of files that are back
    return back_count
