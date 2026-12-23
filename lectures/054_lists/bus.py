"""
Show the stops of a bus line.
"""

CLOSED_STOP = "School"  # stop that is taken out of the line


def print_places(stops: list[str]) -> None:
    """
    Print the first, the second and the last stop, and the number of stops.
    """
    # show the first two stops, an index counts from 0
    print(f"First stop: {stops[0]}")
    print(f"Second stop: {stops[1]}")

    # show the last stop, its index is -1
    print(f"Last stop: {stops[-1]}")

    # show the number of stops, len counts the values
    print(f"Stops: {len(stops)}")


def print_numbered_stops(stops: list[str]) -> None:
    """
    Print the stops below a heading, each one with its number.
    """
    # show the stops with their numbers, enumerate counts from 1
    print("Stops now:")
    for number, stop in enumerate(stops, start=1):
        print(f"{number}. {stop}")


def get_next_stops(stops: list[str]) -> list[str]:
    """
    Get the three stops after the first one, or fewer on a short line.
    """
    # expose a slice, it starts at index 1 and stops before index 4
    return stops[1:4]


def print_parts(stops: list[str]) -> None:
    """
    Print four parts of the line and then the whole line.
    """
    print(f"Next three stops: {get_next_stops(stops)}")

    # show both ends of the line, a slice may leave out one index
    print(f"First two stops: {stops[:2]}")
    print(f"Last two stops: {stops[-2:]}")

    # show all from index 2 on, without an end the slice takes the rest
    print(f"From the third stop: {stops[2:]}")

    # show the whole line, a slice is a new list and changes nothing
    print(f"All stops: {stops}")


def print_night_stops() -> None:
    """
    Print the stops of the night bus.
    """
    # create an empty list, then add the stops one by one
    night_stops: list[str] = []
    night_stops.append("Station")
    night_stops.append("Hospital")

    # show one stop on each line, no number is needed
    print("Night stops:")
    for stop in night_stops:
        print(stop)


def main() -> None:
    """
    Print a bus line, change it and print it again, then print the stops of the night bus.
    """
    stops = ["Station", "Library", "Market", "School", "Hospital"]
    print_places(stops)

    # add one stop at the end and one before index 2
    stops.append("Harbour")
    stops.insert(2, "Museum")

    # remove the closed stop, a missing value would be an error
    if CLOSED_STOP in stops:
        stops.remove(CLOSED_STOP)

    # show the changed line, with numbers and in parts
    print_numbered_stops(stops)
    print_parts(stops)

    # show the night bus, it has a list of its own
    print_night_stops()


if __name__ == "__main__":
    main()
