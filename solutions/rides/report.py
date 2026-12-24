"""
Report the distance and the speed of the bike rides in each month, from a CSV file.
The report also lists the invalid rows of the file.
"""

import argparse
import pathlib

import rides


def get_text(totals: dict[str, tuple[float, int]]) -> str:
    """
    Get a table with one line for each month, its kilometres and its speed, and the total distance below.
    """
    lines = ["month        km   km/h"]
    total = 0.0
    for month, amounts in totals.items():
        km, minutes = amounts
        total += km

        # the speed of a month comes from all its kilometres and all its minutes
        speed = rides.get_speed(km=km, minutes=minutes)
        lines.append(f"{month}  {km:>6.1f}  {speed:>5.1f}")

    # one decimal, like the numbers in the file
    lines.append(f"total    {total:>6.1f}")
    return "\n".join(lines)


def main() -> None:
    """
    Print the table of the months of the file that the command names, then its bad rows.
    """
    parser = argparse.ArgumentParser(description="Report the bike rides of each month.")
    parser.add_argument("file", help="CSV file with the columns date, km and minutes")
    arguments = parser.parse_args()

    # the name of the file comes from the command, not from the program
    all_rides, problems = rides.read_rides(pathlib.Path(arguments.file))
    print(f"valid rides: {len(all_rides)}")

    # the table is built as one string and printed here
    totals = rides.get_months(all_rides)
    print(get_text(totals))

    # each message names the line of a bad row
    for problem in problems:
        print(problem)


if __name__ == "__main__":
    main()
