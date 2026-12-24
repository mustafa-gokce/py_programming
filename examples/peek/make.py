"""
Write the files of the folder holiday again, each with a fixed time of its last change.
"""

import datetime
import os
import pathlib

# the path of each file, its text and the month of its last change
FILES = [
    ("holiday/beach.jpg", "photo of the beach at noon\n", 7),
    ("holiday/harbour.jpg", "photo of the harbour\n", 7),
    ("holiday/market.jpg", "photo of the market\n", 8),
    ("holiday/notes.txt", "train to the coast at 8:15\nroom for two nights\n", 6),
    ("holiday/plan.txt", "day 1: beach\nday 2: market\n", 5),
    ("holiday/maps/town.pdf", "map of the old town\n", 4),
]


def main() -> None:
    """
    Write each file and set the time of its last change.
    """
    for name, text, month in FILES:
        path = pathlib.Path(name)

        # newline="" keeps each \n as it is, so a file has the same size on Windows and on Linux
        path.write_text(text, encoding="utf-8", newline="")

        # noon on a fixed day, as a number of seconds
        seconds = datetime.datetime(year=2026, month=month, day=15, hour=12).timestamp()

        # utime sets two times: the last access and the last change
        os.utime(path, (seconds, seconds))


if __name__ == "__main__":
    main()
