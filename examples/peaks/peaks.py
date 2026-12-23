"""
Show four mountains and their heights as a table with straight columns.
"""

# each mountain has a name and a height in metres, the highest first
PEAKS = [("Everest", 8849), ("Denali", 6190), ("Matterhorn", 4478), ("Zugspitze", 2962)]

# the four columns of the table have 4, 12, 6 and 8 characters
TABLE_WIDTH = 30


def main() -> None:
    """
    Print a heading, a line and one row for each mountain.
    """
    # < puts a value at the left of its width, > at the right
    print(f"{'No':<4}{'Name':<12}{'m':>6}{'km':>8}")
    print("-" * TABLE_WIDTH)

    # 02 fills the number with a zero, .2f keeps two decimal places
    for place, peak in enumerate(PEAKS, start=1):
        name, height = peak
        kilometres = height / 1000
        print(f"{place:02}  {name:<12}{height:>6}{kilometres:>8.2f}")


if __name__ == "__main__":
    main()
