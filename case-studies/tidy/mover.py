"""
Move the files of a plan, and never write over one.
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
    return path


def load_log(log_path: pathlib.Path) -> list[list[str]]:
    """
    Get the moves that are in the log file, or an empty list when there is no log yet.
    """
    if not log_path.is_file():
        return []
    with open(log_path, encoding="utf-8") as file:
        return json.load(file)


def save_log(log_path: pathlib.Path, log: list[list[str]]) -> None:
    """
    Write the moves into the log file, each one as the old and the new path.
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
        # parents=True also creates the folder of the type, above the folder of the month
        move.target.parent.mkdir(parents=True, exist_ok=True)
        target = get_free_path(move.target)
        move.source.rename(target)

        # saved after each move, so that a later error cannot lose the moves made before it
        log.append([str(move.source.relative_to(folder)), str(target.relative_to(folder))])
        save_log(log_path=log_path, log=log)


def undo(log_path: pathlib.Path) -> int:
    """
    Move the files of the log back, empty the log and get the number of files that were moved.
    """
    if not log_path.is_file():
        return 0
    log = load_log(log_path)

    # the paths in the log start at the folder that holds it
    folder = log_path.parent
    back_count = 0
    for source, target in log:
        path = folder / target

        # a file that was deleted or moved since then is left out
        if not path.is_file():
            continue

        # a new file may have the old name by now
        path.rename(get_free_path(folder / source))
        back_count += 1

    # an empty log, so that no move is undone twice
    save_log(log_path=log_path, log=[])
    return back_count
