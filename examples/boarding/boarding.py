"""
Print a boarding card: the parts of the date in another order, and the seat before and after a change of the row.
"""


def main() -> None:
    """
    Take the date apart, read the row of the seat and create a seat in row D.
    """
    date = "2027-05-14"
    seat = "C07"

    # a slice of a string is a new string, and its end index is not part of it
    year = date[:4]
    month = date[5:7]
    day = date[8:]
    print(f"Date: {day}.{month}.{year}")

    # the first character of the seat is the letter of the row
    print(f"Seat: {seat}, row {seat[0]}")

    # a string cannot be changed, so we join the new letter and the rest to a new string
    seat = "D" + seat[1:]
    print(f"New seat: {seat}")


if __name__ == "__main__":
    main()
