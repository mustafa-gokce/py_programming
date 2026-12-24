"""
Keep concerts as records of a data class and count the days until each one.
"""

import dataclasses
import datetime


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


def main() -> None:
    """
    Create two concerts and print how many days are left until each one.
    """
    first = Concert(band="Northern Lights", day=datetime.date(2027, 7, 3), price=18.5)

    # a day can also be read from a text in the form year, month, day
    second_day = datetime.date.fromisoformat("2027-08-14")
    second = Concert(band="Blue Harbor", day=second_day, price=24.0)

    # a fixed day instead of the real one, so that every run prints the same
    today = datetime.date(2027, 5, 1)

    # one line for each concert, with the year and the month of its day
    for concert in [first, second]:
        days_left = get_days_left(concert=concert, today=today)
        print(f"{concert.band}: {days_left} days left, month {concert.day:%Y-%m}")

    # a data class also knows how to print a whole object
    print(first)
    print(second)


if __name__ == "__main__":
    main()
