"""
Report the electricity used in each month and in total, from a CSV file.
The report also lists the invalid rows of the file.
"""

import argparse
import pathlib

import months
import pages
import readings


def main() -> None:
    """
    Print the table of the months of the file that the command names, then its bad rows.
    """
    parser = argparse.ArgumentParser(
        description="Report the electricity used in each month.",
    )
    parser.add_argument("file", help="CSV file with the columns day and kwh")
    arguments = parser.parse_args()

    # read the file that the command names
    all_readings, problems = readings.read_readings(pathlib.Path(arguments.file))
    print(f"valid readings: {len(all_readings)}")

    # show the table, it is one text
    totals = months.get_months(all_readings)
    print(pages.get_text(totals))

    # warn the user, each message names the line of a bad row
    for problem in problems:
        print(problem)


if __name__ == "__main__":
    main()
