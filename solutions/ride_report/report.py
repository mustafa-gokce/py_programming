"""
Report the distance and the speed of the bike rides in each month, from a CSV file.
The report also lists the invalid rows of the file.
"""

import argparse
import pathlib

import rides


def get_text(totals: dict[str, tuple[float, int]]) -> str:
    """
    Get a table with the distance and the speed of each month, and the total below.
    """
    lines = ["month        km   km/h"]
    for month, amounts in totals.items():
        kilometres, minutes = amounts

        # calculate the speed from all kilometres and all minutes
        speed = rides.get_speed(kilometres=kilometres, minutes=minutes)
        lines.append(f"{month}  {kilometres:>6.1f}  {speed:>5.1f}")

    # add the total, with one decimal like the file
    total = sum([kilometres for kilometres, _ in totals.values()])
    lines.append(f"total    {total:>6.1f}")

    # expose the table as one text
    return "\n".join(lines)


def main() -> None:
    """
    Print the table of the months of the file that the command names, then its bad rows.
    """
    parser = argparse.ArgumentParser(description="Report the bike rides of each month.")
    parser.add_argument("file", help="CSV file with the columns date, km and minutes")
    arguments = parser.parse_args()

    # read the file that the command names
    all_rides, problems = rides.read_rides(pathlib.Path(arguments.file))
    print(f"valid rides: {len(all_rides)}")

    # show the table, it is one text
    totals = rides.get_months(all_rides)
    print(get_text(totals))

    # warn the user, each message names the line of a bad row
    for problem in problems:
        print(problem)


if __name__ == "__main__":
    main()
