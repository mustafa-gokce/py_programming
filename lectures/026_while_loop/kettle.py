BOILING_TEMPERATURE = 100  # degrees Celsius
HEATING_STEP = 10  # degrees in each iteration

# set the start value, the condition needs it before the loop
temperature = 20

# heat the water, the change moves the condition towards False
while temperature < BOILING_TEMPERATURE:
    print(f"{temperature} degrees")
    temperature += HEATING_STEP

# notify the user, this line is not indented and runs once
print(f"The water boils at {temperature} degrees.")
