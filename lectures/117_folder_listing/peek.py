"""
List what is in a folder, with the month and size of each file, and count the extensions.
"""

import argparse
import datetime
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


def get_facts(path: pathlib.Path) -> str:
    """
    Get the month of the last change and the size of a file.
    """
    # read the time and the size, one call of stat gives both
    details = path.stat()

    # turn the time into a date, it counts the seconds since 1970
    change_time = datetime.datetime.fromtimestamp(details.st_mtime)

    # expose the month and the size
    return f"{change_time:%Y-%m}  {details.st_size:>3} bytes"


def get_line(path: pathlib.Path) -> str:
    """
    Get the line of a folder, or the line of a file with its facts.
    """
    if path.is_dir():
        return f"folder  {path.name}"

    # expose the line of the file
    return f"file    {path.name:<12} {get_facts(path)}"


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
