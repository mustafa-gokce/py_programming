"""
Show how many readings of the file meter.csv are valid, and its invalid rows.
"""

import pathlib

import readings

METER_FILE = pathlib.Path("meter.csv")  # readings, in the folder of the program


def main() -> None:
    """
    Print the number of valid readings in meter.csv, and the bad rows.
    """
    all_readings, problems = readings.read_readings(METER_FILE)
    print(f"valid readings: {len(all_readings)}")

    # warn the user, each message names the line of a bad row
    for problem in problems:
        print(problem)


if __name__ == "__main__":
    main()
