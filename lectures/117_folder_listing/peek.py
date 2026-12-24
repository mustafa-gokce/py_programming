"""
List what is in a folder and count the extensions of its files.
"""

import argparse
import pathlib


def get_extensions(folder: pathlib.Path) -> dict[str, int]:
    """
    Get the number of files in a folder for each extension.
    """
    extensions: dict[str, int] = {}
    for path in sorted(folder.iterdir()):
        if path.is_file():
            extensions[path.suffix] = extensions.get(path.suffix, 0) + 1

    # expose the count of each extension
    return extensions


def get_line(path: pathlib.Path) -> str:
    """
    Get the line of a folder, or the line of a file with the parts of its path.
    """
    if path.is_dir():
        return f"folder  {path.name}"

    # take the path apart, the file itself is not opened
    parts = f"stem {path.stem}, suffix {path.suffix}, parent {path.parent}"

    # expose the line of the file
    return f"file    {path.name}: {parts}"


def main() -> None:
    """
    Print the content of a folder, then the count of each extension.
    """
    parser = argparse.ArgumentParser(
        description="List a folder and count its file extensions.",
    )
    parser.add_argument("folder", help="the folder to list")
    arguments = parser.parse_args()

    # folder must exist
    folder = pathlib.Path(arguments.folder)
    if not folder.is_dir():
        # warn the user
        warning_message = f"{folder} is not a folder"
        parser.error(warning_message)

    # iterate over the sorted paths, iterdir promises no order
    for path in sorted(folder.iterdir()):
        print(get_line(path))

    # print the count of each extension below an empty line
    print()
    for suffix, count in get_extensions(folder).items():
        print(f"{suffix}: {count}")


if __name__ == "__main__":
    main()
