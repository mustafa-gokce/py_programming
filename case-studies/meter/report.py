"""
Report the electricity used in each month and in total, from the readings of a meter in meter.csv.
The report also lists the invalid rows of the file.
"""

import pathlib

import readings


def main() -> None:
    """
    Print the number of valid readings in meter.csv, and the bad rows.
    """
    all_readings, problems = readings.read_readings(pathlib.Path("meter.csv"))
    print(f"valid readings: {len(all_readings)}")

    # each message names the line of a bad row
    for problem in problems:
        print(problem)


if __name__ == "__main__":
    main()
