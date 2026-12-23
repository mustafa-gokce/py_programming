# keep the flight, its gate and the minutes until it leaves
flight = "NA 418"
gate = "B12"
minutes = 155

# show two sentences, the f puts values in place of the braces
print(f"Flight {flight} leaves from gate {gate}.")
print(f"Departure is in {minutes // 60} hours and {minutes % 60} minutes.")
