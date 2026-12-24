"""
Plan into which folder each file goes, by its type and month.
"""

import dataclasses
import datetime
import pathlib

# folder of each extension, in lower case
FOLDERS = {".jpg": "pictures", ".pdf": "documents", ".txt": "documents", ".mp3": "music"}

OTHER_FOLDER = "other"  # for an extension that is not in the table
LOG_NAME = "tidy-log.json"  # record of the moves, in the sorted folder


@dataclasses.dataclass(frozen=True)
class Move:
    """
    Move of one file, from its place now to the place where it belongs.
    """

    source: pathlib.Path  # where the file is now
    target: pathlib.Path  # where the file belongs


def get_kind(path: pathlib.Path) -> str:
    """
    Get the folder name for the type of a file.
    """
    # expose the folder, lower makes .JPG and .jpg the same key
    return FOLDERS.get(path.suffix.lower(), OTHER_FOLDER)


def get_month(path: pathlib.Path) -> str:
    """
    Get the month of the last change of a file, such as 2026-03.
    """
    change_time = datetime.datetime.fromtimestamp(path.stat().st_mtime)

    # expose the year and the month
    return f"{change_time:%Y-%m}"


def create_plan(folder: pathlib.Path) -> list[Move]:
    """
    Create one move for each file of a folder, and leave the files where they are.
    """
    moves: list[Move] = []

    # iterate over the sorted paths, iterdir promises no order
    for path in sorted(folder.iterdir()):
        if path.is_file() and path.name != LOG_NAME:
            target = folder / get_kind(path) / get_month(path) / path.name
            moves.append(Move(source=path, target=target))

    # expose the plan, no file has moved
    return moves
