STORM_SPEED = 75  # kilometres per hour
STRONG_WIND_SPEED = 50  # kilometres per hour
BREEZE_SPEED = 20  # kilometres per hour

# ask for the wind speed, the comparisons need a number
speed = int(input("Wind speed in kilometres per hour: "))

# check the highest speed first, the first true condition wins
if speed >= STORM_SPEED:
    print("storm")
elif speed >= STRONG_WIND_SPEED:
    print("strong wind")
elif speed >= BREEZE_SPEED:
    print("breeze")
else:
    print("calm")
