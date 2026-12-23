LOW_CHARGE = 20  # percent, only a charge below it is low
FULL_CHARGE = 100  # percent

# set the charge in percent, change it to try another value
charge = 15

# compare the charge, = assigns a value and == compares two
low = charge < LOW_CHARGE
full = charge == FULL_CHARGE

# show the charge and the results of the two comparisons
print(f"Charge: {charge} percent")
print(f"Battery low: {low}")
print(f"Battery full: {full}")
