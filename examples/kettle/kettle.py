BOILING_TEMPERATURE = 100  # degrees Celsius
HEATING_STEP = 10  # degrees in each iteration

# the condition needs a value before it is checked for the first time
temperature = 20

# the change in the loop body brings the condition closer to False
while temperature < BOILING_TEMPERATURE:
    print(f"{temperature} degrees")
    temperature += HEATING_STEP

# not indented, so it runs once, after the loop has ended
print(f"The water boils at {temperature} degrees.")
