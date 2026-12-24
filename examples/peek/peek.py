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
    return extensions


def get_facts(path: pathlib.Path) -> str:
    """
    Get the month of the last change and the size of a file.
    """
    # one call of stat gives the time and the size
    details = path.stat()

    # st_mtime counts the seconds since the start of 1970
    changed = datetime.datetime.fromtimestamp(details.st_mtime)
    return f"{changed:%Y-%m}  {details.st_size:>3} bytes"


def main() -> None:
    """
    Print the content of the folder that the command names, then the count of each extension.
    """
    parser = argparse.ArgumentParser(description="List a folder and count its file extensions.")
    parser.add_argument("folder", help="the folder to list")
    arguments = parser.parse_args()
    folder = pathlib.Path(arguments.folder)
    if not folder.is_dir():
        parser.error(f"{folder} is not a folder")

    # iterdir gives the paths in no fixed order, sorted makes it the same in every run
    for path in sorted(folder.iterdir()):
        if path.is_dir():
            print(f"folder  {path.name}")
        else:
            print(f"file    {path.name:<12} {get_facts(path)}")

    # a blank line, then one line for each extension
    print()
    for suffix, count in get_extensions(folder).items():
        print(f"{suffix}: {count}")


if __name__ == "__main__":
    main()
