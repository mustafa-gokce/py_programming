"""
Count how often each kind of vehicle passed on a road.
"""

TODAY_VEHICLES = ("car", "bus", "car", "bike", "car", "bus")  # passed in this order
YESTERDAY_VEHICLES = ("car", "truck", "car")  # passed in this order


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


def get_new_kinds(vehicles: tuple[str, ...], old_vehicles: tuple[str, ...]) -> set[str]:
    """
    Get the kinds of the vehicles that the old ones do not have.
    """
    # expose the new kinds, a set holds each one once
    return set(vehicles) - set(old_vehicles)


def main() -> None:
    """
    Print the counts of today as a table, then the kinds of today and the new ones.
    """
    counts = get_counts(TODAY_VEHICLES)
    print(f"{'Vehicle':<8}{'Count':>5}")

    # show the counts, sorted brings the vehicles into alphabetical order
    for vehicle, count in sorted(counts.items()):
        print(f"{vehicle:<8}{count:>5}")

    # show the kinds of today, a set has no order and sorted gives it one
    print(f"Kinds today: {sorted(set(TODAY_VEHICLES))}")
    new_kinds = get_new_kinds(vehicles=TODAY_VEHICLES, old_vehicles=YESTERDAY_VEHICLES)
    print(f"New today: {sorted(new_kinds)}")


if __name__ == "__main__":
    main()
