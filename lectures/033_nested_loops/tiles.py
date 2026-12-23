ROW_COUNT = 4  # tiles from top to bottom
COLUMN_COUNT = 8  # tiles from left to right

# iterate over the rows, each one runs the whole inner loop
for row in range(ROW_COUNT):
    for column in range(COLUMN_COUNT):
        # choose the tile, an even sum gives a dark one
        if (row + column) % 2 == 0:
            print("#", end="")
        else:
            print(".", end="")

    # end the line, once after the tiles of each row
    print()
