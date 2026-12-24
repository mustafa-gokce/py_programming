"""
Plan into which folder each file goes, by its type and month.
"""

import dataclasses
import datetime
import pathlib

# the folder for each extension, in lower case
FOLDERS = {".jpg": "pictures", ".pdf": "documents", ".txt": "documents", ".mp3": "music"}

# the file in the sorted folder that records the moves
LOG_NAME = "tidy-log.json"


@dataclasses.dataclass
class Move:
    """
    One file, where it is now and where it belongs.
    """

    source: pathlib.Path
    target: pathlib.Path


def get_kind(path: pathlib.Path) -> str:
    """
    Get the folder name for the type of a file.
    """
    # lower makes .JPG and .jpg the same key
    return FOLDERS.get(path.suffix.lower(), "other")


def get_month(path: pathlib.Path) -> str:
    """
    Get the month of the last change of a file, such as 2026-03.
    """
    changed = datetime.datetime.fromtimestamp(path.stat().st_mtime)
    return f"{changed:%Y-%m}"


def make_plan(folder: pathlib.Path) -> list[Move]:
    """
    Get one move for each file of a folder, and leave the files where they are.
    """
    moves: list[Move] = []

    # iterdir promises no order, sorted gives the same plan in every run
    for path in sorted(folder.iterdir()):
        if path.is_file() and path.name != LOG_NAME:
            target = folder / get_kind(path) / get_month(path) / path.name
            moves.append(Move(source=path, target=target))
    return moves
