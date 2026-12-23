"""
Show the stops of a bus line.
"""


def main() -> None:
    """
    Print the first, the second and the last stop, and the number of stops.
    Then change the line, and make a list for the night bus.
    """
    stops = ["Station", "Library", "Market", "School", "Hospital"]

    # an index counts from 0
    print(f"First stop: {stops[0]}")
    print(f"Second stop: {stops[1]}")

    # -1 is the index of the last value
    print(f"Last stop: {stops[-1]}")

    # len gives the number of values
    print(f"Stops: {len(stops)}")

    # append adds at the end, insert adds before the value at an index
    stops.append("Harbour")
    stops.insert(2, "Museum")

    # remove fails with an error for a missing value, so we check with in
    closed_stop = "School"
    if closed_stop in stops:
        stops.remove(closed_stop)
    print(f"Stops now: {stops}")

    # the night bus starts with an empty list and gets its stops one by one
    night_stops = []
    night_stops.append("Station")
    night_stops.append("Hospital")
    print(f"Night stops: {night_stops}")


if __name__ == "__main__":
    main()
