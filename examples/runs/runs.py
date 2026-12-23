"""
Show the number, the average, the best and the slowest of the times of some runs.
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


def main() -> None:
    """
    Print the number of runs, their average, the best time and the slowest time.
    """
    times = [15.2, 14.6, 14.9, 14.1]
    print(f"Runs: {len(times)}")
    print(f"Average: {get_average(times):.1f} s")
    print(f"Best: {get_best(times)} s")
    print(f"Slowest: {max(times)} s")


if __name__ == "__main__":
    main()
