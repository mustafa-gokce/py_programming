LOW_CHARGE = 20  # percent

# input returns a string, but the comparison needs a number
charge = int(input("Battery charge in percent: "))

# the indented lines run only when the condition is true
if charge < LOW_CHARGE:
    print("Warning: the battery is low.")
    print("Please connect the charger.")

# this line is not indented, so it runs in both cases
print(f"Charge: {charge} percent")
