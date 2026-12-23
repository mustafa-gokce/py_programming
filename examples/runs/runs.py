"""
Show the number, the average, the best and the slowest of the times of some runs, and sort them.
"""


def get_average(times: list[float]) -> float:
    """
    Get the average of the times in seconds, 0.0 when there are no runs.
    """
    # without runs, len is 0, and a division by 0 is an error
    if not times:
        return 0.0
    return sum(times) / len(times)


def get_best(times: list[float]) -> float:
    """
    Get the shortest of the times in seconds, 0.0 when there are no runs.
    """
    # min needs at least one value
    if not times:
        return 0.0
    return min(times)


def get_fastest(times: list[float], count: int) -> list[float]:
    """
    Get the count shortest of the times, the shortest first, and leave the list as it is.
    """
    # sorted returns a new list, so times keeps its order
    ordered = sorted(times)
    return ordered[:count]


def get_valid(times: list[float]) -> list[float]:
    """
    Get the times without the runs of 0 seconds, in a new list.
    """
    valid: list[float] = []
    for seconds in times:
        if seconds != 0:
            valid.append(seconds)
    return valid


def get_range(times: list[float]) -> tuple[float, float]:
    """
    Get the shortest and the longest of the times in seconds, 0.0 for both when there are no runs.
    """
    # min and max need at least one value
    if not times:
        return 0.0, 0.0
    return min(times), max(times)


def main() -> None:
    """
    Print the number of runs, their average, best and slowest time, the fastest three and all times from slow to fast.
    """
    times = [15.2, 14.6, 14.9, 14.1]
    print(f"Runs: {len(times)}")
    print(f"Average: {get_average(times):.1f} s")
    print(f"Best: {get_best(times)} s")
    fastest, slowest = get_range(times)
    print(f"Range: {fastest} s to {slowest} s")
    print(f"Fastest three: {get_fastest(times=times, count=3)}")

    # sort changes the list itself and returns None, so it stands on a line of its own
    times.sort(reverse=True)
    print(f"Slowest first: {times}")


if __name__ == "__main__":
    main()
