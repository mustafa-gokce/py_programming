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
    Count the vehicles of today and print the counts as a table.
    """
    counts = get_counts(TODAY_VEHICLES)
    print(f"{'Vehicle':<8}{'Count':>5}")

    # show the counts, sorted brings the vehicles into alphabetical order
    for vehicle, count in sorted(counts.items()):
        print(f"{vehicle:<8}{count:>5}")


if __name__ == "__main__":
    main()
