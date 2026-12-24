"""
Read the file with the bike rides, and add up the distance and the time of each month.
"""

import csv
import dataclasses
import datetime
import pathlib


@dataclasses.dataclass
class Ride:
    """
    One ride with the bike.
    """

    day: datetime.date
    km: float
    minutes: int


def parse_row(row: list[str]) -> Ride:
    """
    Get the ride of a row, or raise a ValueError when the row is wrong.
    """
    # a distance typed as 12,5 makes four values out of the row
    if len(row) != 3:
        raise ValueError("a row needs a date, kilometres and minutes")

    # each conversion raises a ValueError for a text it cannot read
    day = datetime.date.fromisoformat(row[0])
    ride = Ride(day=day, km=float(row[1]), minutes=int(row[2]))

    # the speed is divided by the minutes later, so 0 is not allowed
    if ride.minutes < 1:
        raise ValueError("the minutes must be more than zero")
    return ride


def read_rides(path: pathlib.Path) -> tuple[list[Ride], list[str]]:
    """
    Get the rides of the file, and a message for each row that is wrong.
    """
    all_rides: list[Ride] = []
    problems: list[str] = []

    # csv asks for newline=""
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        # the first row holds the names of the columns
        next(reader)

        # the data starts at line 2, so the count starts there too
        for number, row in enumerate(reader, start=2):
            try:
                all_rides.append(parse_row(row))
            except ValueError as error:
                problems.append(f"line {number}: {error}")
    return all_rides, problems


def get_months(all_rides: list[Ride]) -> dict[str, tuple[float, int]]:
    """
    Get the kilometres and the minutes of each month.
    """
    totals: dict[str, tuple[float, int]] = {}
    for ride in all_rides:
        month = f"{ride.day:%Y-%m}"
        km, minutes = totals.get(month, (0.0, 0))
        totals[month] = (km + ride.km, minutes + ride.minutes)
    return totals


def get_speed(km: float, minutes: int) -> float:
    """
    Get the speed in kilometres per hour.
    """
    return km / (minutes / 60)
