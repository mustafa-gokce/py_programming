"""
Report the electricity used in each month and in total, from the readings of a meter in meter.csv.
The report also lists the invalid rows of the file.
"""

import csv


def main() -> None:
    """
    Print the rows of the file as they are, the header too.
    """
    # csv asks for newline=""
    with open("meter.csv", encoding="utf-8", newline="") as file:
        # each row is a list of strings, so a wrong value is printed like any other
        for row in csv.reader(file):
            print(row)


if __name__ == "__main__":
    main()
