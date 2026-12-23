# the flight, its gate and the time until it leaves
flight = "NA 418"
gate = "B12"
minutes = 155

# the f in front of the quotes puts the values in the place of the braces
print(f"Flight {flight} leaves from gate {gate}.")
print(f"Departure is in {minutes // 60} hours and {minutes % 60} minutes.")
