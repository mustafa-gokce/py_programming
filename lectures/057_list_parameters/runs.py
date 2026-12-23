"""
Show the number of some runs, their average, best and slowest time, and sort them.
"""


def get_average(times: list[float]) -> float:
    """
    Get the average of the times in seconds, 0.0 when there are no runs.
    """
    # times must not be empty, a division by 0 is an error
    if not times:
        return 0.0

    # expose the average
    return sum(times) / len(times)


def get_best(times: list[float]) -> float:
    """
    Get the shortest of the times in seconds, 0.0 when there are no runs.
    """
    # times must not be empty, min needs at least one value
    if not times:
        return 0.0

    # expose the best time
    return min(times)


def get_fastest(times: list[float], count: int) -> list[float]:
    """
    Get the count shortest of the times, the shortest first, and leave the list as it is.
    """
    # create a sorted list, times keeps its order
    sorted_times = sorted(times)

    # expose the fastest runs, they stand at the start
    return sorted_times[:count]


def get_valid(times: list[float]) -> list[float]:
    """
    Get the times in a new list, without 0, which stands for a run without a time.
    """
    valid_times: list[float] = []
    for seconds in times:
        if seconds != 0:
            valid_times.append(seconds)

    # expose the times of the real runs
    return valid_times


def main() -> None:
    """
    Print the number of runs, their average, the best time and the slowest time.
    Then print the fastest three and all times from slow to fast.
    """
    times = [15.2, 14.6, 14.9, 14.1]
    print(f"Runs: {len(times)}")
    print(f"Average: {get_average(times):.1f} s")
    print(f"Best: {get_best(times)} s")
    print(f"Slowest: {max(times)} s")
    print(f"Fastest three: {get_fastest(times=times, count=3)}")

    # sort the list itself from slow to fast, sort returns None
    times.sort(reverse=True)
    print(f"Slowest first: {times}")


if __name__ == "__main__":
    main()
