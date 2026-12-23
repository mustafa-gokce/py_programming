"""
Count how often each kind of vehicle passed on a road.
"""


def get_counts(vehicles: list[str]) -> dict[str, int]:
    """
    Get the number of times that each vehicle occurs in the list.
    """
    # the key is a vehicle, the value is its count so far
    counts: dict[str, int] = {}
    for vehicle in vehicles:
        counts[vehicle] = counts.get(vehicle, 0) + 1
    return counts


def main() -> None:
    """
    Count the vehicles of a short list and print the dictionary.
    """
    vehicles = ["car", "bus", "car", "bike", "car", "bus"]
    print(get_counts(vehicles))


if __name__ == "__main__":
    main()
