"""
Rename the photos of a folder to their month, a label and a number.
"""

import argparse
import pathlib

import plan


def get_target(source: pathlib.Path, label: str, number: int) -> pathlib.Path:
    """
    Get the new path of a photo, such as "2027-05 lake 001.jpg" in the same folder.
    """
    return source.parent / f"{plan.get_month(source)} {label} {number:03}.jpg"


def make_plan(folder: pathlib.Path, label: str) -> list[plan.Move]:
    """
    Get one move for each camera photo of a folder, and leave the files as they are.
    """
    moves: list[plan.Move] = []
    number = 1

    # sorted numbers the photos in the order of their camera names
    for path in sorted(folder.iterdir()):
        # only photos with a name from the camera, .JPG counts like .jpg
        if not path.name.startswith("IMG_") or path.suffix.lower() != ".jpg":
            continue

        # count on while a file has the new name, so that no photo is written over
        while get_target(source=path, label=label, number=number).exists():
            number += 1
        moves.append(plan.Move(source=path, target=get_target(source=path, label=label, number=number)))
        number += 1
    return moves


def apply(moves: list[plan.Move]) -> None:
    """
    Rename each file of the plan.
    """
    for move in moves:
        move.source.rename(move.target)


def main() -> None:
    """
    Print the new names for the photos of a folder, and rename them only with --apply.
    """
    parser = argparse.ArgumentParser(description="Rename the photos of a folder.")
    parser.add_argument("folder", help="the folder with the photos")
    parser.add_argument("label", help="a word for the new names, such as lake")
    parser.add_argument("--apply", action="store_true", help="rename the files, not only show the new names")
    arguments = parser.parse_args()
    folder = pathlib.Path(arguments.folder)
    if not folder.is_dir():
        parser.error(f"{folder} is no folder")

    # the preview shows names without the folder
    moves = make_plan(folder=folder, label=arguments.label)
    for move in moves:
        print(f"{move.source.name} -> {move.target.name}")

    # renaming changes files, so it has to be asked for
    if not arguments.apply:
        print("Nothing was renamed. Add --apply to rename the photos.")
        return
    apply(moves)


if __name__ == "__main__":
    main()
