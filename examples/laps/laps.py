# input returns a string, also when you type digits
answer = input("How many laps? ")

# int makes a whole number from the string
laps = int(answer)

# one lap is four kilometres long
print(f"Distance: {laps * 4} km")
