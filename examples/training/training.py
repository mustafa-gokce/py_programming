FIRST_DAY_PUSH_UPS = 10
EXTRA_PER_DAY = 5  # push-ups more than the day before

# the total starts before the loop, or every iteration would set it back to zero
total = 0

# range(1, 8) gives the numbers from 1 to 7, the end 8 is not included
for day in range(1, 8):
    push_ups = FIRST_DAY_PUSH_UPS + (day - 1) * EXTRA_PER_DAY
    print(f"Day {day}: {push_ups} push-ups")
    total += push_ups

# not indented, so it runs once, after the loop
print(f"Week: {total} push-ups")
