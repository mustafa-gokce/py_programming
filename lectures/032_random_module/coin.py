import random

TOSS_COUNT = 10  # tosses in one run
HEADS = 1  # a number for each side, because randint returns numbers
TAILS = 2  # the other side
SEED = 3  # start of the random numbers, any number would do

# set the seed, every run gets the same random numbers
random.seed(SEED)

# create the count before the loop, each toss can add to it
head_count = 0

# iterate over the tosses, randint gives HEADS or TAILS
for toss in range(1, TOSS_COUNT + 1):
    side = random.randint(HEADS, TAILS)
    if side == HEADS:
        print(f"Toss {toss}: heads")
        head_count += 1
    else:
        print(f"Toss {toss}: tails")

# show the count, this line is not indented and runs once
print(f"Heads: {head_count} of {TOSS_COUNT}")
