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


def get_new_kinds(today: list[str], yesterday: list[str]) -> set[str]:
    """
    Get the kinds of vehicle that are in the list of today and not in the list of yesterday.
    """
    # a set holds each value only once, and - keeps what only the first set has
    return set(today) - set(yesterday)


def main() -> None:
    """
    Print the counts of a short list of vehicles as a table, then the kinds of today and the new ones.
    """
    vehicles = ["car", "bus", "car", "bike", "car", "bus"]
    counts = get_counts(vehicles)
    print(f"{'Vehicle':<8}{'Count':>5}")

    # without sorted, the rows keep the order in which the vehicles were first counted
    for vehicle, count in sorted(counts.items()):
        print(f"{vehicle:<8}{count:>5}")

    # a set has no order, so sorted makes a list with a fixed order for printing
    print(f"Kinds today: {sorted(set(vehicles))}")
    yesterday = ["car", "truck", "car"]
    new_kinds = get_new_kinds(today=vehicles, yesterday=yesterday)
    print(f"New today: {sorted(new_kinds)}")


if __name__ == "__main__":
    main()
