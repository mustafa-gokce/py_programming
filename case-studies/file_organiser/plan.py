"""
Plan into which folder each file goes, by its type and month.
"""

import datetime
import pathlib

# folder of each extension, in lower case
FOLDERS = {".jpg": "pictures", ".pdf": "documents", ".txt": "documents", ".mp3": "music"}

OTHER_FOLDER = "other"  # for an extension that is not in the table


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
