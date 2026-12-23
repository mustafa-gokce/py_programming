LITRES_PER_CUBIC_METRE = 1000
LITRES_PER_MINUTE = 20  # the flow of our garden hose


def get_volume(length: float, width: float, depth: float) -> float:
    # return ends the function at once, so a depth below zero never reaches the last line
    if depth < 0:
        return 0
    return length * width * depth


# the call is replaced by the value that the function returns
volume = get_volume(8, 4, 1.5)
print(f"Volume: {volume} cubic metres")

# the returned value is a number, so we can calculate with it
litres = volume * LITRES_PER_CUBIC_METRE
hours = litres / LITRES_PER_MINUTE / 60
print(f"Time to fill: {hours} hours")

# a depth below zero is a typing mistake
print(f"Volume with depth -1.5: {get_volume(8, 4, -1.5)}")
