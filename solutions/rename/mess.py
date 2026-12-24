"""
Make the test folder mess with four photos and a text file, each with a fixed time of its last change.
"""

import datetime
import os
import pathlib

# the name of each file, its text and the month of its last change
FILES = [
    ("IMG_2031.jpg", "photo of the shore\n", 5),
    ("IMG_2032.jpg", "photo of a boat\n", 5),
    ("IMG_2033.JPG", "photo of the water\n", 5),
    ("IMG_2040.jpg", "photo of the hills\n", 6),
    ("notes.txt", "label the photos of the lake\n", 6),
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
        seconds = datetime.datetime(year=2027, month=month, day=15, hour=12).timestamp()
        os.utime(path, (seconds, seconds))


if __name__ == "__main__":
    main()
