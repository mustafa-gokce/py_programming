FIRST_DAY_PUSH_UPS = 10  # the start, every other day has more
EXTRA_PER_DAY = 5  # push-ups more than the day before

# iterate over the days from 1 to 7, the end 8 is not included
for day in range(1, 8):
    push_ups = FIRST_DAY_PUSH_UPS + (day - 1) * EXTRA_PER_DAY
    print(f"Day {day}: {push_ups} push-ups")
