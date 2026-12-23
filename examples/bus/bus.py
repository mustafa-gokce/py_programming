"""
Show the stops of a bus line.
"""


def main() -> None:
    """
    Print the first, the second and the last stop, and the number of stops.
    """
    stops = ["Station", "Library", "Market", "School", "Hospital"]

    # an index counts from 0
    print(f"First stop: {stops[0]}")
    print(f"Second stop: {stops[1]}")

    # -1 is the index of the last value
    print(f"Last stop: {stops[-1]}")

    # len gives the number of values
    print(f"Stops: {len(stops)}")


if __name__ == "__main__":
    main()
