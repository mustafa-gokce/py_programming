"""
Make the test folder mess with six small files, each with a fixed time of its last change.
"""

import datetime
import os
import pathlib

# the name of each file, its text and the month of its last change
FILES = [
    ("beach.jpg", "photo of the beach\n", 3),
    ("harbour.JPG", "photo of the harbour\n", 4),
    ("invoice.pdf", "invoice for the new printer\n", 3),
    ("notes.txt", "call the bank on Monday\n", 5),
    ("song.mp3", "recording of a song\n", 4),
    ("backup.zip", "copy of old letters\n", 5),
]


def main() -> None:
    """
    Write each file into the folder mess and set the time of its last change.
    """
    folder = pathlib.Path("mess")
    folder.mkdir(exist_ok=True)
    for name, text, month in FILES:
        path = folder / name
        path.write_text(text, encoding="utf-8", newline="")

        # noon on a fixed day, so that the month is the same on each computer
        seconds = datetime.datetime(year=2026, month=month, day=15, hour=12).timestamp()
        os.utime(path, (seconds, seconds))


if __name__ == "__main__":
    main()
