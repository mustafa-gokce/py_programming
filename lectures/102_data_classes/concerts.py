"""
Keep concerts as records of a data class and print them.
"""

import dataclasses


@dataclasses.dataclass(frozen=True)
class Concert:
    """
    One concert with its band, its day and the price of a ticket.
    """

    band: str  # name of the band
    day: str  # year, month and day, such as 2027-07-03
    price: float  # euros for one ticket


def main() -> None:
    """
    Create two concerts and print them.
    """
    first_concert = Concert(band="Northern Lights", day="2027-07-03", price=18.5)
    second_concert = Concert(band="Blue Harbor", day="2027-08-14", price=24.0)

    # show some fields, a dot reads one field of one object
    print(f"{first_concert.band}: {first_concert.price} euros")
    print(f"{second_concert.band}: {second_concert.price} euros")

    # show both objects, a data class knows how to print them
    print(first_concert)
    print(second_concert)


if __name__ == "__main__":
    main()
