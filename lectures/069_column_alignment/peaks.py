"""
Show four mountains and their heights as a table with straight columns.
"""

# name and height in metres of each mountain, the highest one first
PEAKS = (("Everest", 8849), ("Denali", 6190), ("Matterhorn", 4478), ("Zugspitze", 2962))

METRES_PER_KILOMETRE = 1000  # metres
TABLE_WIDTH = 4 + 12 + 6 + 8  # characters, the widths of the four columns


def get_row(place: int, name: str, height: int) -> str:
    """
    Get the row of one mountain, with its height in metres and in kilometres.
    """
    kilometres = height / METRES_PER_KILOMETRE

    # expose the row, 02 puts a zero in front and .2f keeps two decimal places
    return f"{place:02}  {name:<12}{height:>6}{kilometres:>8.2f}"


def main() -> None:
    """
    Print a heading, a line and one row for each mountain.
    """
    # show the heading, < puts a title at the left of its width and > at the right
    print(f"{'No':<4}{'Name':<12}{'m':>6}{'km':>8}")
    print("-" * TABLE_WIDTH)

    # show the mountains, their places start at 1
    for place, peak in enumerate(PEAKS, start=1):
        name, height = peak
        print(get_row(place=place, name=name, height=height))


if __name__ == "__main__":
    main()
