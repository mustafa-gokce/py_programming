ROW_COUNT = 4
COLUMN_COUNT = 8

# the inner loop runs from start to end in each iteration of the outer loop
for row in range(ROW_COUNT):
    for column in range(COLUMN_COUNT):
        # an even sum is a dark tile, so dark and light take turns
        if (row + column) % 2 == 0:
            print("#", end="")
        else:
            print(".", end="")

    # this ends the line, once after the tiles of each row
    print()
