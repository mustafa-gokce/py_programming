LOW_CHARGE = 20  # percent, only a charge below it is low

# ask for the charge, the comparison needs a number
charge = int(input("Battery charge in percent: "))

# notify the user, exactly one of the two blocks runs
if charge < LOW_CHARGE:
    print("Warning: the battery is low.")
    print("Please connect the charger.")
else:
    print("The battery has enough charge.")

# show the charge in both cases, this line is not indented
print(f"Charge: {charge} percent")
