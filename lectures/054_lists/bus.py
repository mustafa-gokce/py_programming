"""
Show the stops of a bus line.
"""

CLOSED_STOP = "School"  # stop that is taken out of the line


def print_night_stops() -> None:
    """
    Print the stops of the night bus.
    """
    # create an empty list, then add the stops one by one
    night_stops = []
    night_stops.append("Station")
    night_stops.append("Hospital")

    # show one stop on each line, no number is needed
    print("Night stops:")
    for stop in night_stops:
        print(stop)


def main() -> None:
    """
    Print the first, the second and the last stop, and the number of stops.
    Then change the line and print it with numbers, and print the stops of the night bus.
    """
    stops = ["Station", "Library", "Market", "School", "Hospital"]

    # show the first two stops, an index counts from 0
    print(f"First stop: {stops[0]}")
    print(f"Second stop: {stops[1]}")

    # show the last stop, its index is -1
    print(f"Last stop: {stops[-1]}")

    # show the number of stops, len counts the values
    print(f"Stops: {len(stops)}")

    # add one stop at the end and one before index 2
    stops.append("Harbour")
    stops.insert(2, "Museum")

    # remove the closed stop, a missing value would be an error
    if CLOSED_STOP in stops:
        stops.remove(CLOSED_STOP)

    # show the stops with their numbers, enumerate counts from 1
    print("Stops now:")
    for number, stop in enumerate(stops, start=1):
        print(f"{number}. {stop}")

    # show the night bus, it has a list of its own
    print_night_stops()


if __name__ == "__main__":
    main()
