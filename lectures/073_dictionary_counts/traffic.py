"""
Count how often each kind of vehicle passed on a road.
"""

TODAY_VEHICLES = ("car", "bus", "car", "bike", "car", "bus")  # passed in this order


def get_counts(vehicles: tuple[str, ...]) -> dict[str, int]:
    """
    Get how many times each kind of vehicle passed.
    """
    # count each vehicle, the key is its kind and the value is the count so far
    counts: dict[str, int] = {}
    for vehicle in vehicles:
        counts[vehicle] = counts.get(vehicle, 0) + 1

    # expose the counts
    return counts


def main() -> None:
    """
    Count the vehicles of today and print the dictionary.
    """
    print(get_counts(TODAY_VEHICLES))


if __name__ == "__main__":
    main()
