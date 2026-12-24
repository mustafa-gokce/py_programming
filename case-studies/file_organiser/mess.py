"""
Create the test folder mess with six small files, each with a fixed time.
"""

import datetime
import os
import pathlib

FOLDER = pathlib.Path("mess")  # test folder beside this program

# name of each file, its text and the month of its last change
FILES = (
    ("beach.jpg", "photo of the beach\n", 3),
    ("harbour.JPG", "photo of the harbour\n", 4),
    ("invoice.pdf", "invoice for the new printer\n", 3),
    ("notes.txt", "call the bank on Monday\n", 5),
    ("song.mp3", "recording of a song\n", 4),
    ("backup.zip", "copy of old letters\n", 5),
)

CHANGE_YEAR = 2026  # year of the last change of every file
CHANGE_DAY = 15  # middle of the month, so no time zone changes the month
NOON_HOUR = 12  # hour of the last change


def main() -> None:
    """
    Write each file into the folder mess and set the time of its last change.
    """
    FOLDER.mkdir(exist_ok=True)
    for name, text, month in FILES:
        path = FOLDER / name
        path.write_text(text, encoding="utf-8", newline="")

        # set the time to noon, the month is then the same everywhere
        noon = datetime.datetime(CHANGE_YEAR, month, CHANGE_DAY, NOON_HOUR)
        seconds = noon.timestamp()
        os.utime(path, (seconds, seconds))


if __name__ == "__main__":
    main()
