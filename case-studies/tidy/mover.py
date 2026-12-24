"""
Move the files of a plan, and never write over one.
"""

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


def apply(moves: list[plan.Move]) -> None:
    """
    Create the folders of the plan and move each file there.
    """
    for move in moves:
        # parents=True also creates the folder of the type, above the folder of the month
        move.target.parent.mkdir(parents=True, exist_ok=True)
        move.source.rename(get_free_path(move.target))
