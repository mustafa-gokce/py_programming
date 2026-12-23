"""
Show the stops of a bus line.
"""


def main() -> None:
    """
    Print the first, the second and the last stop, and the number of stops.
    Then change the line, print it with numbers and in parts, and make a list for the night bus.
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

    # enumerate gives pairs of number and stop, here counted from 1
    print("Stops now:")
    for number, stop in enumerate(stops, start=1):
        print(f"{number}. {stop}")

    # this slice starts at index 1 and stops before index 4
    print(f"Next three stops: {stops[1:4]}")

    # without a start it begins with the first value, without an end it goes to the last
    print(f"First two stops: {stops[:2]}")
    print(f"Last two stops: {stops[-2:]}")

    # an end behind the last value is no error, the slice has what is there
    print(f"From the third stop: {stops[2:99]}")

    # a slice is a new list, so the line still has all its stops
    print(f"All stops: {stops}")

    # the night bus starts with an empty list and gets its stops one by one
    night_stops = []
    night_stops.append("Station")
    night_stops.append("Hospital")

    # no number is needed here, so for alone is enough
    print("Night stops:")
    for stop in night_stops:
        print(stop)


if __name__ == "__main__":
    main()
