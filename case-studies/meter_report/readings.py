"""
Read the meter file: a valid row becomes a reading, a bad row becomes a message.
"""

import csv
import dataclasses
import datetime
import pathlib


@dataclasses.dataclass(frozen=True)
class Reading:
    """
    One reading of the meter.
    """

    day: datetime.date  # day on which the meter was read
    value: int  # number on the meter, in kilowatt hours


def parse_row(row: list[str]) -> Reading:
    """
    Parse a row into a reading, a wrong row raises a ValueError.
    """
    # row must have two values, 2027-04-30,1,935 has three
    if len(row) != 2:
        raise ValueError("a row needs a day and a value")

    # convert both texts, a wrong one raises a ValueError
    day = datetime.date.fromisoformat(row[0])
    value = int(row[1])

    # expose the reading
    return Reading(day=day, value=value)


def read_readings(path: pathlib.Path) -> tuple[list[Reading], list[str]]:
    """
    Read the readings of the file, and collect a message for each row that is wrong.
    """
    all_readings: list[Reading] = []
    problems: list[str] = []

    # open the file, csv asks for newline=""
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        # leave out the first row, it holds the names of the columns
        next(reader)

        # iterate over the rows, the data starts at line 2
        for number, row in enumerate(reader, start=2):
            try:
                all_readings.append(parse_row(row))
            except ValueError as error:
                problems.append(f"line {number}: {error}")

    # expose both lists, the caller decides about the problems
    return all_readings, problems
