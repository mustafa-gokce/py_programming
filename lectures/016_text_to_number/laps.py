LAP_LENGTH = 4  # kilometres

# ask for the laps, the calculation needs a number
answer = input("How many laps? ")
lap_count = int(answer)

# calculate the distance of all laps and show it
distance = lap_count * LAP_LENGTH
print(f"Distance: {distance} km")
