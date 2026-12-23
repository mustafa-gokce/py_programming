"""
Print a boarding card: the day of the flight first, the seat before and after a change.
"""

DATE = "2027-05-14"  # day of the flight, the year stands first


def get_card_date(date: str) -> str:
    """
    Get a date with its day first, as the boarding card shows it.
    """
    # take the date 2027-05-14 apart, the end index is not part of a slice
    year = date[:4]
    month = date[5:7]
    day = date[8:]

    # expose the date with dots
    return f"{day}.{month}.{year}"


def main() -> None:
    """
    Print the date, the letter of the seat and a new seat with the letter D.
    """
    seat = "C07"
    print(f"Date: {get_card_date(DATE)}")

    # show the seat, its first character is the letter
    print(f"Seat: {seat}, letter {seat[0]}")

    # create a new seat from the new letter and the rest, a string cannot be changed
    seat = "D" + seat[1:]
    print(f"New seat: {seat}")


if __name__ == "__main__":
    main()
