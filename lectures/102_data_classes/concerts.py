"""
Read concerts from a CSV file and list them by day and by price.
"""

import csv
import dataclasses
import datetime
import pathlib

CONCERTS_FILE = pathlib.Path("concerts.csv")  # in the folder of the program
TODAY = datetime.date(2027, 5, 1)  # fixed, so that every run prints the same
PRICE_LIMIT = 20.0  # euros, only cheaper concerts are listed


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
    Read the concerts and print them by day, then by price with the highest first.
    Then print the names of all bands, and of those with a low price.
    """
    concerts = read_concerts(CONCERTS_FILE)

    # sort by day, sorted calls get_day for each concert
    concerts_by_day = sorted(concerts, key=get_day)
    print("By day:")
    print_concerts(concerts=concerts_by_day, today=TODAY)

    # sort by price, reverse=True puts the highest one first
    concerts_by_price = sorted(concerts, key=get_price, reverse=True)
    print("By price, highest first:")
    print_concerts(concerts=concerts_by_price, today=TODAY)

    # collect all bands, the brackets build a new list
    bands = [concert.band for concert in concerts]
    print("All bands:")
    print(bands)

    # collect the cheap bands, if leaves out the other concerts
    cheap_bands = [concert.band for concert in concerts if concert.price < PRICE_LIMIT]
    print(f"Bands below {PRICE_LIMIT:.2f}:")
    print(cheap_bands)


if __name__ == "__main__":
    main()
