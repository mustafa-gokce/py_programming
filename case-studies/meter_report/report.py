"""
Show the electricity used in each month, from the file meter.csv.
The program also lists the invalid rows of the file.
"""

import pathlib

import months
import readings

METER_FILE = pathlib.Path("meter.csv")  # readings, in the folder of the program


def main() -> None:
    """
    Print the number of valid readings in meter.csv, and the bad rows.
    Then print the consumption of each month.
    """
    all_readings, problems = readings.read_readings(METER_FILE)
    print(f"valid readings: {len(all_readings)}")

    # warn the user, each message names the line of a bad row
    for problem in problems:
        print(problem)

    # show the consumption, each month has its number of units
    print(months.get_months(all_readings))


if __name__ == "__main__":
    main()
