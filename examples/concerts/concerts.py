"""
Read concerts from a CSV file into records of a data class and count the days until each one.
"""

import csv
import dataclasses
import datetime
import pathlib


@dataclasses.dataclass
class Concert:
    """
    One concert with its band, its day and the price of a ticket.
    """

    band: str
    day: datetime.date
    price: float


def get_days_left(concert: Concert, today: datetime.date) -> int:
    """
    Get the number of days from today to the day of a concert.
    """
    difference = concert.day - today
    return difference.days


def read_concerts(path: pathlib.Path) -> list[Concert]:
    """
    Read the concerts of a CSV file, one from each row below the header.
    """
    concerts: list[Concert] = []

    # csv asks for newline=""
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        # the first row holds the names of the columns
        next(reader)

        # a row is a list of strings, so the day and the price are converted
        for row in reader:
            day = datetime.date.fromisoformat(row[1])
            concert = Concert(band=row[0], day=day, price=float(row[2]))
            concerts.append(concert)
    return concerts


def main() -> None:
    """
    Read the concerts and print how many days are left until each one.
    """
    concerts = read_concerts(pathlib.Path("concerts.csv"))

    # a fixed day instead of the real one, so that every run prints the same
    today = datetime.date(2027, 5, 1)

    # one line for each concert, with the year and the month of its day
    for concert in concerts:
        days_left = get_days_left(concert=concert, today=today)
        print(f"{concert.band}: {days_left} days left, month {concert.day:%Y-%m}")

    # the whole object of the fourth row, the one with commas in its name
    print(concerts[3])


if __name__ == "__main__":
    main()
