# calculate the price of three cups of coffee
price = 2.80
cups = 3
total = price * cups

# show the total, it is a little off, the computer cannot store 2.8 exactly
print(f"Total without a format: {total}")

# show the total again, .2f asks for two decimal places
print(f"Total with two decimal places: {total:.2f}")

# show the value of total, the format did not change it
print(f"Value of total: {total}")
