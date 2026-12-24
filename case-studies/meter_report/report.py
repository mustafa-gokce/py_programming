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
    parser.add_argument(
        "--html",
        metavar="FILE",
        help="also write the report as an HTML page to FILE",
    )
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

    # write the page, without --html the name is None
    if arguments.html is not None:
        page = pages.get_html(title=pages.REPORT_TITLE, totals=totals)
        with open(arguments.html, "w", encoding="utf-8") as file:
            file.write(page)
        print(f"page written to {arguments.html}")


if __name__ == "__main__":
    main()
