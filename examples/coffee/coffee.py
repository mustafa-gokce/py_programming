# three cups of coffee at the same price
price = 2.80
cups = 3
total = price * cups

# 2.8 is stored only approximately, so the result is a little off
print(f"Total without a format: {total}")

# .2f shows two decimal places in the output
print(f"Total with two decimal places: {total:.2f}")

# the format did not change the value of total
print(f"Value of total: {total}")
