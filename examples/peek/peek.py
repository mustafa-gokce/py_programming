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
    return extensions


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
            print(f"file    {path.name}: stem {path.stem}, suffix {path.suffix}, parent {path.parent}")

    # a blank line, then one line for each extension
    print()
    for suffix, count in get_extensions(folder).items():
        print(f"{suffix}: {count}")


if __name__ == "__main__":
    main()
