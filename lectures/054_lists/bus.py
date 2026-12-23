"""
Show the stops of a bus line.
"""


def main() -> None:
    """
    Print the first, the second and the last stop, and the number of stops.
    """
    stops = ["Station", "Library", "Market", "School", "Hospital"]

    # show the first two stops, an index counts from 0
    print(f"First stop: {stops[0]}")
    print(f"Second stop: {stops[1]}")

    # show the last stop, its index is -1
    print(f"Last stop: {stops[-1]}")

    # show the number of stops, len counts the values
    print(f"Stops: {len(stops)}")


if __name__ == "__main__":
    main()
