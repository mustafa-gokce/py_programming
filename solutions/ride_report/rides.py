"""
Read the file with the bike rides, and add up the distance and the time of each month.
"""

import csv
import dataclasses
import datetime
import pathlib

MINUTES_PER_HOUR = 60  # to get hours from minutes


@dataclasses.dataclass(frozen=True)
class Ride:
    """
    One ride with the bike.
    """

    day: datetime.date  # day of the ride
    kilometres: float  # distance
    minutes: int  # time on the bike


def parse_row(row: list[str]) -> Ride:
    """
    Parse a row into a ride, a wrong row raises a ValueError.
    """
    # row must have three values, the distance 12,5 makes four
    if len(row) != 3:
        raise ValueError("a row needs a date, kilometres and minutes")

    # convert the texts, a wrong one raises a ValueError
    day = datetime.date.fromisoformat(row[0])
    kilometres = float(row[1])

    # minutes must be more than zero, the speed divides by them
    minutes = int(row[2])
    if minutes < 1:
        raise ValueError("the minutes must be more than zero")

    # expose the ride
    return Ride(day=day, kilometres=kilometres, minutes=minutes)


def read_rides(path: pathlib.Path) -> tuple[list[Ride], list[str]]:
    """
    Read the rides of the file, and collect a message for each row that is wrong.
    """
    all_rides: list[Ride] = []
    problems: list[str] = []

    # open the file, csv asks for newline=""
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        # leave out the first row, it holds the names of the columns
        next(reader)

        # iterate over the rows, the data starts at line 2
        for number, row in enumerate(reader, start=2):
            try:
                all_rides.append(parse_row(row))
            except ValueError as error:
                problems.append(f"line {number}: {error}")

    # expose both lists, the caller decides about the problems
    return all_rides, problems


def get_months(all_rides: list[Ride]) -> dict[str, tuple[float, int]]:
    """
    Get the kilometres and the minutes of each month.
    """
    totals: dict[str, tuple[float, int]] = {}
    for ride in all_rides:
        month = f"{ride.day:%Y-%m}"
        kilometres, minutes = totals.get(month, (0.0, 0))
        totals[month] = (kilometres + ride.kilometres, minutes + ride.minutes)

    # expose the months
    return totals


def get_speed(kilometres: float, minutes: int) -> float:
    """
    Get the speed in kilometres per hour.
    """
    return kilometres / (minutes / MINUTES_PER_HOUR)
