"""
Keep concerts as records of a data class and count the days until each one.
"""

import dataclasses
import datetime

TODAY = datetime.date(2027, 5, 1)  # fixed, so that every run prints the same
FIRST_DAY = datetime.date(2027, 7, 3)  # day of the first concert
SECOND_DAY_TEXT = "2027-08-14"  # day of the second one, as a file would hold it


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


def main() -> None:
    """
    Create two concerts and print how many days are left until each one.
    """
    first_concert = Concert(band="Northern Lights", day=FIRST_DAY, price=18.5)

    # read the second day from a text, the year stands first
    second_day = datetime.date.fromisoformat(SECOND_DAY_TEXT)
    second_concert = Concert(band="Blue Harbor", day=second_day, price=24.0)

    # iterate over the concerts, %Y-%m gives year and month
    for concert in (first_concert, second_concert):
        days_left = get_days_left(concert=concert, today=TODAY)
        print(f"{concert.band}: {days_left} days left, month {concert.day:%Y-%m}")

    # show both objects, a data class knows how to print them
    print(first_concert)
    print(second_concert)


if __name__ == "__main__":
    main()
