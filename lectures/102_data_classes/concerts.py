"""
Read concerts from a CSV file and count the days until each one.
"""

import csv
import dataclasses
import datetime
import pathlib

CONCERTS_FILE = pathlib.Path("concerts.csv")  # in the folder of the program
TODAY = datetime.date(2027, 5, 1)  # fixed, so that every run prints the same


@dataclasses.dataclass(frozen=True)
class Concert:
    """
    One concert with its band, its day and the price of a ticket.
    """

    band: str  # name of the band
    day: datetime.date  # day of the concert, without a time
    price: float  # euros for one ticket


def get_days_left(concert: Concert, today: datetime.date) -> int:
    """
    Get the number of days from today to the day of a concert.
    """
    difference = concert.day - today

    # expose the number of days
    return difference.days


def read_concerts(path: pathlib.Path) -> list[Concert]:
    """
    Read the concerts of a CSV file, one from each row below the header.
    """
    concerts: list[Concert] = []

    # open the file, csv asks for newline=""
    with open(path, encoding="utf-8", newline="") as file:
        reader = csv.reader(file)

        # leave out the first row, it holds the names of the columns
        next(reader)

        # create a concert from each row, all its values are strings
        for row in reader:
            day = datetime.date.fromisoformat(row[1])
            concert = Concert(band=row[0], day=day, price=float(row[2]))
            concerts.append(concert)

    # expose the concerts
    return concerts


def main() -> None:
    """
    Read the concerts and print how many days are left until each one.
    """
    concerts = read_concerts(CONCERTS_FILE)

    # iterate over the concerts, %Y-%m gives year and month
    for concert in concerts:
        days_left = get_days_left(concert=concert, today=TODAY)
        print(f"{concert.band}: {days_left} days left, month {concert.day:%Y-%m}")

    # show the whole fourth concert, its name has a comma
    print(concerts[3])


if __name__ == "__main__":
    main()
