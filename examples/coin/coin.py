import random

TOSS_COUNT = 10
HEADS = 1
TAILS = 2

# with the same seed, every run gets the same random numbers
random.seed(3)

# the count starts before the loop, like a total
head_count = 0

# randint can give both ends, so each toss is HEADS or TAILS
for toss in range(1, TOSS_COUNT + 1):
    side = random.randint(HEADS, TAILS)
    if side == HEADS:
        print(f"Toss {toss}: heads")
        head_count += 1
    else:
        print(f"Toss {toss}: tails")

# not indented, so it runs once, after the loop
print(f"Heads: {head_count} of {TOSS_COUNT}")
