"""
Keep concerts as records of a data class and print them.
"""

import dataclasses


@dataclasses.dataclass
class Concert:
    """
    One concert with its band, its day and the price of a ticket.
    """

    band: str
    day: str
    price: float


def main() -> None:
    """
    Create two concerts and print them.
    """
    first = Concert(band="Northern Lights", day="2027-07-03", price=18.5)
    second = Concert(band="Blue Harbor", day="2027-08-14", price=24.0)

    # a dot reads one field of one object
    print(f"{first.band}: {first.price} euros")
    print(f"{second.band}: {second.price} euros")

    # a data class also knows how to print a whole object
    print(first)
    print(second)


if __name__ == "__main__":
    main()
