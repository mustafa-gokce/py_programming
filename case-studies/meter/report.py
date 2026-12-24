"""
Report the electricity used in each month and in total, from the readings of a meter in meter.csv.
The report also lists the invalid rows of the file.
"""

import pathlib

import months
import readings


def main() -> None:
    """
    Print the valid readings and bad rows of meter.csv, and the consumption of each month.
    """
    all_readings, problems = readings.read_readings(pathlib.Path("meter.csv"))
    print(f"valid readings: {len(all_readings)}")

    # each message names the line of a bad row
    for problem in problems:
        print(problem)

    # one entry for each month: year and month, then the units used
    print(months.get_months(all_readings))


if __name__ == "__main__":
    main()
