FIRST_DAY_PUSH_UPS = 10
EXTRA_PER_DAY = 5  # push-ups more than the day before


def get_total(days: int) -> int:
    # the total starts before the loop, or every iteration would set it back to zero
    total = 0

    # the end of range is not included, so it is one more than the number of days
    for day in range(1, days + 1):
        push_ups = FIRST_DAY_PUSH_UPS + (day - 1) * EXTRA_PER_DAY
        total += push_ups

    # not indented under for, so it runs once, after the loop
    return total


# a training week has seven days
print(f"Week: {get_total(7)} push-ups")
