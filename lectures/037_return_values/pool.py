LITRES_PER_CUBIC_METRE = 1000  # a cube with sides of one metre
LITRES_PER_MINUTE = 20  # the flow of our garden hose
MINUTES_PER_HOUR = 60  # turns minutes into hours


def get_volume(length: float, width: float, depth: float) -> float:
    # depth must not be below zero, return ends the function at once
    if depth < 0:
        return 0
    return length * width * depth


# get the volume, the returned value replaces the call
volume = get_volume(8, 4, 1.5)
print(f"Volume: {volume} cubic metres")

# calculate the time to fill, the returned value is a number
litres = volume * LITRES_PER_CUBIC_METRE
hours = litres / LITRES_PER_MINUTE / MINUTES_PER_HOUR
print(f"Time to fill: {hours} hours")

# try a depth below zero, it is a typing mistake
print(f"Volume with depth -1.5: {get_volume(8, 4, -1.5)}")
