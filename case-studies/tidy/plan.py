"""
Plan into which folder each file goes, by its type and month.
"""

import datetime
import pathlib

# the folder for each extension, in lower case
FOLDERS = {".jpg": "pictures", ".pdf": "documents", ".txt": "documents", ".mp3": "music"}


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
