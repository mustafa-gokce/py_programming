LOW_CHARGE = 20  # percent, only a charge below it is low

# ask for the charge, the comparison needs a number
charge = int(input("Battery charge in percent: "))

# warn the user, the indented lines need a true condition
if charge < LOW_CHARGE:
    print("Warning: the battery is low.")
    print("Please connect the charger.")

# show the charge in both cases, this line is not indented
print(f"Charge: {charge} percent")
