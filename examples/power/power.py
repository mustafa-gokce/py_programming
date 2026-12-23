LOW_CHARGE = 20  # percent

# input returns a string, but the comparison needs a number
charge = int(input("Battery charge in percent: "))

# exactly one of the two blocks runs
if charge < LOW_CHARGE:
    print("Warning: the battery is low.")
    print("Please connect the charger.")
else:
    print("The battery has enough charge.")

# this line is not indented, so it runs in both cases
print(f"Charge: {charge} percent")
