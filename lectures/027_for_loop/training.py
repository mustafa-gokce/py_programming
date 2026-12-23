FIRST_DAY_PUSH_UPS = 10  # the start, every other day has more
EXTRA_PER_DAY = 5  # push-ups more than the day before


def get_total(day_count: int) -> int:
    # create the total before the loop, each iteration adds to it
    total = 0

    # iterate over the days, the end of range is not included
    for day in range(1, day_count + 1):
        push_ups = FIRST_DAY_PUSH_UPS + (day - 1) * EXTRA_PER_DAY
        total += push_ups

    # expose the total, it is complete only after the loop
    return total


# show the total of a training week, it has seven days
print(f"Week: {get_total(7)} push-ups")
