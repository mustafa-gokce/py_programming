"""
List the concerts of a CSV file, by day or by price, with an optional price limit.
"""

import argparse
import csv
import dataclasses
import datetime
import math
import pathlib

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


def get_ordered_concerts(concerts: list[Concert], by_price: bool) -> list[Concert]:
    """
    Get the concerts in the order of their prices, or of their days.
    """
    if by_price:
        return sorted(concerts, key=get_price)

    # expose them by day
    return sorted(concerts, key=get_day)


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


def print_concerts(concerts: list[Concert], today: datetime.date) -> None:
    """
    Print one line for each concert, in the order of the list.
    """
    for concert in concerts:
        days_left = get_days_left(concert=concert, today=today)
        price_as_text = f"{concert.price:.2f}"
        print(f"{concert.day}  {price_as_text}  in {days_left:>3} days  {concert.band}")


def main() -> None:
    """
    Read the file that the command names and print its concerts, as the options ask.
    """
    # describe the command, a name with dashes is an option
    parser = argparse.ArgumentParser(description="List the concerts of a CSV file.")
    parser.add_argument("file", help="CSV file with the columns band, day and price")
    parser.add_argument(
        "--below",
        type=float,
        default=math.inf,
        metavar="PRICE",
        help="only prices below PRICE",
    )
    parser.add_argument(
        "--by-price",
        action="store_true",
        help="sort by price instead of by day",
    )
    arguments = parser.parse_args()

    # read the concerts, arguments.file holds the typed name
    concerts = read_concerts(pathlib.Path(arguments.file))

    # choose the concerts, without --below the limit is infinity
    chosen_concerts = [concert for concert in concerts if concert.price < arguments.below]

    # sort the concerts, --by-price becomes by_price
    ordered_concerts = get_ordered_concerts(
        concerts=chosen_concerts,
        by_price=arguments.by_price,
    )

    # show the concerts
    print_concerts(concerts=ordered_concerts, today=TODAY)


if __name__ == "__main__":
    main()
