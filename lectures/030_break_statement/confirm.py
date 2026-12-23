# ask until the answer is yes or no, only break ends this loop
while True:
    answer = input("Delete the file? ")
    if answer == "yes" or answer == "no":
        break
    print("Please type yes or no.")

# show the answer, the program goes on here after break
print(f"Your answer: {answer}")
