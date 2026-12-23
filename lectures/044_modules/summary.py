"""
Show how many files and folders there are.
"""

import plural

FOLDER_COUNT = 3  # folders of the example, the program asks only for the files


def main() -> None:
    """
    Ask for the number of files and show the content of a folder.
    """
    file_count = int(input("Number of files: "))
    file_text = plural.get_text(count=file_count, one="file", many="files")
    folder_text = plural.get_text(count=FOLDER_COUNT, one="folder", many="folders")
    print(f"{file_text}, {folder_text}")


if __name__ == "__main__":
    main()
