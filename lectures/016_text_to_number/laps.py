# ask for the laps, input returns a string also for digits
answer = input("How many laps? ")

# convert the answer, int makes a whole number from the string
laps = int(answer)

# show the distance, one lap is four kilometres long
print(f"Distance: {laps * 4} km")
