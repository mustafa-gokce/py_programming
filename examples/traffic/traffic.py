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
    Count the vehicles of a short list and print the counts as a table.
    """
    vehicles = ["car", "bus", "car", "bike", "car", "bus"]
    counts = get_counts(vehicles)
    print(f"{'Vehicle':<8}{'Count':>5}")

    # without sorted, the rows keep the order in which the vehicles were first counted
    for vehicle, count in sorted(counts.items()):
        print(f"{vehicle:<8}{count:>5}")


if __name__ == "__main__":
    main()
