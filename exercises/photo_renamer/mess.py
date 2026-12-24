"""
Create the test folder mess with four photos and a text file, each with a fixed time.
"""

import datetime
import os
import pathlib

FOLDER = pathlib.Path("mess")  # test folder beside this program

# name of each file, its text and the month of its last change
FILES = (
    ("IMG_2031.jpg", "photo of the shore\n", 5),
    ("IMG_2032.jpg", "photo of a boat\n", 5),
    ("IMG_2033.JPG", "photo of the water\n", 5),
    ("IMG_2040.jpg", "photo of the hills\n", 6),
    ("notes.txt", "label the photos of the lake\n", 6),
)

CHANGE_YEAR = 2027  # year of the last change of every file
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
