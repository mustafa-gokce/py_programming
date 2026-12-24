"""
List the concerts of a CSV file, by day or by price, with an optional price limit.
"""

import argparse
import csv
import dataclasses
import datetime
import math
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


def get_price(concert: Concert) -> float:
    """
    Get the price of a ticket for a concert.
    """
    return concert.price


def get_day(concert: Concert) -> datetime.date:
    """
    Get the day of a concert.
    """
    return concert.day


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


def print_concerts(concerts: list[Concert], today: datetime.date) -> None:
    """
    Print one line for each concert, in the order of the list.
    """
    for concert in concerts:
        days_left = get_days_left(concert=concert, today=today)
        print(f"{concert.day}  {concert.price:.2f}  in {days_left:>3} days  {concert.band}")


def main() -> None:
    """
    Read the file that the command names and print its concerts, as the options ask.
    """
    # a name without dashes is an argument that must be given, a name with dashes is an option
    parser = argparse.ArgumentParser(description="List the concerts of a CSV file.")
    parser.add_argument("file", help="CSV file with the columns band, day and price")
    parser.add_argument("--below", type=float, default=math.inf, metavar="PRICE", help="only prices below PRICE")
    parser.add_argument("--by-price", action="store_true", help="sort by price instead of by day")
    arguments = parser.parse_args()

    # arguments.file holds the text that was typed for file
    concerts = read_concerts(pathlib.Path(arguments.file))

    # without --below the limit is infinity, so every concert passes
    chosen = [concert for concert in concerts if concert.price < arguments.below]

    # --by-price becomes by_price, which is True only when the command has the option
    if arguments.by_price:
        chosen = sorted(chosen, key=get_price)
    else:
        chosen = sorted(chosen, key=get_day)

    # a fixed day instead of the real one, so that every run prints the same
    today = datetime.date(2027, 5, 1)
    print_concerts(concerts=chosen, today=today)


if __name__ == "__main__":
    main()
