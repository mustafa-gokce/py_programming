"""
Show the rows of the file meter.csv as they are.
"""

import csv

METER_FILE = "meter.csv"  # readings of the meter, in the folder of the program


def main() -> None:
    """
    Print the rows of the file as they are, the header too.
    """
    # open the file, csv asks for newline=""
    with open(METER_FILE, encoding="utf-8", newline="") as file:
        # show each row, a wrong value is a string like any other
        for row in csv.reader(file):
            print(row)


if __name__ == "__main__":
    main()
