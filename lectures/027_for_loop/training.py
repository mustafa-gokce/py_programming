FIRST_DAY_PUSH_UPS = 10  # the start, every other day has more
EXTRA_PER_DAY = 5  # push-ups more than the day before

# create the total before the loop, each iteration adds to it
total = 0

# iterate over the days from 1 to 7, the end 8 is not included
for day in range(1, 8):
    push_ups = FIRST_DAY_PUSH_UPS + (day - 1) * EXTRA_PER_DAY
    print(f"Day {day}: {push_ups} push-ups")
    total += push_ups

# show the total, this line is not indented and runs once
print(f"Week: {total} push-ups")
