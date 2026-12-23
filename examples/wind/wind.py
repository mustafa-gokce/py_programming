STORM_SPEED = 75
STRONG_WIND_SPEED = 50
BREEZE_SPEED = 20

# input returns a string, but the comparisons need a number
speed = int(input("Wind speed in kilometres per hour: "))

# the first true condition wins, so the highest speed comes first
if speed >= STORM_SPEED:
    print("storm")
elif speed >= STRONG_WIND_SPEED:
    print("strong wind")
elif speed >= BREEZE_SPEED:
    print("breeze")
else:
    print("calm")
