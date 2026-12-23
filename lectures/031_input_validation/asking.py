SCREW_COUNT = 40  # in the box at the start

# ask until it works, int cannot read every text
while True:
    answer = input("Screws added or removed: ")
    try:
        change = int(answer)
        break
    except ValueError:
        print("Please type a whole number.")

# show the new count, change is an integer after break
print(f"Screws in the box: {SCREW_COUNT + change}")
