# True is always true, so only break ends this loop
while True:
    answer = input("Delete the file? ")
    if answer == "yes" or answer == "no":
        break
    print("Please type yes or no.")

# after break, the program goes on here
print(f"Your answer: {answer}")
