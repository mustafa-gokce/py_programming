"""
Report the electricity used in each month and in total, from the readings of a meter in a CSV file.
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
    parser = argparse.ArgumentParser(description="Report the electricity used in each month.")
    parser.add_argument("file", help="CSV file with the columns day and kwh")
    parser.add_argument("--html", metavar="FILE", help="also write the report as an HTML page to FILE")
    arguments = parser.parse_args()

    # the name of the file comes from the command, not from the program
    all_readings, problems = readings.read_readings(pathlib.Path(arguments.file))
    print(f"valid readings: {len(all_readings)}")

    # the table is built as one string and printed here
    totals = months.get_months(all_readings)
    print(pages.get_text(totals))

    # each message names the line of a bad row
    for problem in problems:
        print(problem)

    # without --html the value is None and no file is written
    if arguments.html is not None:
        page = pages.get_html(title="Meter report", totals=totals)
        with open(arguments.html, "w", encoding="utf-8") as file:
            file.write(page)
        print(f"page written to {arguments.html}")


if __name__ == "__main__":
    main()
