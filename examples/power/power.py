LOW_CHARGE = 20  # percent

# the charge of the battery in percent, change it to try another value
charge = 15

# = assigns a value, == compares two values
is_low = charge < LOW_CHARGE
is_full = charge == 100

# show the charge and the results of the two comparisons
print(f"Charge: {charge} percent")
print(f"Battery low: {is_low}")
print(f"Battery full: {is_full}")
