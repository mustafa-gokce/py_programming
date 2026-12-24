"""
Read concerts from a CSV file into records of a data class and list them by day and by price.
"""

import csv
import dataclasses
import datetime
import pathlib

PRICE_LIMIT = 20.0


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
    Read the concerts and print them by day, then by price with the highest first.
    Then print the names of all bands, and of those with a low price.
    """
    concerts = read_concerts(pathlib.Path("concerts.csv"))

    # a fixed day instead of the real one, so that every run prints the same
    today = datetime.date(2027, 5, 1)

    # sorted calls get_day for each concert and compares the days
    by_day = sorted(concerts, key=get_day)
    print("By day:")
    print_concerts(concerts=by_day, today=today)

    # reverse=True turns the order around, so the highest price comes first
    by_price = sorted(concerts, key=get_price, reverse=True)
    print("By price, highest first:")
    print_concerts(concerts=by_price, today=today)

    # a loop inside square brackets builds a new list, here with one name for each concert
    bands = [concert.band for concert in concerts]
    print("All bands:")
    print(bands)

    # with if at the end, only the concerts that pass the condition give their name
    cheap_bands = [concert.band for concert in concerts if concert.price < PRICE_LIMIT]
    print(f"Bands below {PRICE_LIMIT:.2f}:")
    print(cheap_bands)


if __name__ == "__main__":
    main()
