"""
Read the meter file: a valid row becomes a reading, a bad row a message with its line number.
"""

import csv
import dataclasses
import datetime
import pathlib


@dataclasses.dataclass
class Reading:
    """
    One reading of the meter.
    """

    day: datetime.date
    value: int


def parse_row(row: list[str]) -> Reading:
    """
    Get the reading of a row, or raise a ValueError when the row is wrong.
    """
    # without this check, the row 2027-04-30,1,935 would give the value 1
    if len(row) != 2:
        raise ValueError("a row needs a day and a value")

    # both conversions raise a ValueError for a text they cannot read
    day = datetime.date.fromisoformat(row[0])
    return Reading(day=day, value=int(row[1]))


def read_readings(path: pathlib.Path) -> tuple[list[Reading], list[str]]:
    """
    Get the readings of the file, and a message for each row that is wrong.
    """
    all_readings: list[Reading] = []
    problems: list[str] = []

    # csv asks for newline=""
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        # the first row holds the names of the columns
        next(reader)

        # the data starts at line 2, so the count starts there too
        for number, row in enumerate(reader, start=2):
            try:
                all_readings.append(parse_row(row))
            except ValueError as error:
                problems.append(f"line {number}: {error}")
    return all_readings, problems
