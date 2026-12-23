# the hours of seven nights, from Monday to Sunday
total = 7 + 6 + 8 + 6 + 7 + 8 + 7
nights = 7
goal = 7.5

# the sum is not written again, total refers to it
print("Hours of sleep in a week:")
print(total)

# the names say what is divided
print("Hours on an average night:")
print(total / nights)

# what is missing to the goal in all nights
print("Hours short of the goal:")
print(nights * goal - total)
