"""
Write the files of the folder holiday again, each with a fixed time of its last change.
"""

import datetime
import os
import pathlib

# path of each file, its text and the month of its last change
FILES = (
    ("holiday/beach.jpg", "photo of the beach at noon\n", 7),
    ("holiday/harbour.jpg", "photo of the harbour\n", 7),
    ("holiday/market.jpg", "photo of the market\n", 8),
    ("holiday/notes.txt", "train to the coast at 8:15\nroom for two nights\n", 6),
    ("holiday/plan.txt", "day 1: beach\nday 2: market\n", 5),
    ("holiday/maps/town.pdf", "map of the old town\n", 4),
)

CHANGE_YEAR = 2026  # year of the last change of every file
CHANGE_DAY = 15  # middle of the month, so no time zone changes the month
NOON_HOUR = 12  # hour of the last change


def main() -> None:
    """
    Write each file and set the time of its last change.
    """
    for name, text, month in FILES:
        path = pathlib.Path(name)

        # write the text, newline="" keeps the same size on every system
        path.write_text(text, encoding="utf-8", newline="")

        # set the last access and the last change to noon
        noon = datetime.datetime(CHANGE_YEAR, month, CHANGE_DAY, NOON_HOUR)
        seconds = noon.timestamp()
        os.utime(path, (seconds, seconds))


if __name__ == "__main__":
    main()
