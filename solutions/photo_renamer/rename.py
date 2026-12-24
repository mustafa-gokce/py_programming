"""
Rename the photos of a folder to their month, a label and a number.
"""

import argparse
import pathlib

import plan
import settings


def get_target(source: pathlib.Path, label: str, number: int) -> pathlib.Path:
    """
    Get the new path of a photo, such as "2027-05 lake 001.jpg" in the same folder.
    """
    name = f"{plan.get_month(source)} {label} {number:03}"

    # expose the path, the photo stays in its folder
    return source.parent / f"{name}{settings.PHOTO_EXTENSION}"


def create_plan(folder: pathlib.Path, label: str) -> list[plan.Move]:
    """
    Create one move for each camera photo of a folder, and leave the files as they are.
    """
    moves: list[plan.Move] = []
    number = 1

    # iterate over the sorted paths, the numbers follow the camera names
    for path in sorted(folder.iterdir()):
        # the name must come from the camera
        if not path.name.startswith(settings.CAMERA_PREFIX):
            continue

        # the file must be a photo, .JPG counts like .jpg
        if path.suffix.lower() != settings.PHOTO_EXTENSION:
            continue

        # leave out each taken number, or a photo is written over
        while get_target(source=path, label=label, number=number).exists():
            number += 1

        # add the move and count on for the next photo
        target = get_target(source=path, label=label, number=number)
        moves.append(plan.Move(source=path, target=target))
        number += 1

    # expose the plan, no file has a new name yet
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
    parser.add_argument(
        "--apply",
        action="store_true",
        help="rename the files, not only show the new names",
    )
    arguments = parser.parse_args()

    # folder must exist
    folder = pathlib.Path(arguments.folder)
    if not folder.is_dir():
        # warn the user
        warning_message = f"{folder} is not a folder"
        parser.error(warning_message)

    # print the plan, the names are enough without the folder
    moves = create_plan(folder=folder, label=arguments.label)
    for move in moves:
        print(f"{move.source.name} -> {move.target.name}")

    # renaming must be asked for, it changes files
    if not arguments.apply:
        print("Nothing was renamed. Add --apply to rename the photos.")
        return

    # rename the photos as planned
    apply(moves)


if __name__ == "__main__":
    main()
