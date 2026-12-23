BREAK_MINUTES = 15

# input returns a string, but we calculate with numbers
film_minutes = int(input("Film length in minutes: "))
available_minutes = int(input("Available time in minutes: "))

# the break needs more time, so it is checked first, and <= still allows an exact fit
if film_minutes + BREAK_MINUTES <= available_minutes:
    print("The film fits, with a break.")
elif film_minutes <= available_minutes:
    print("The film fits, but only without a break.")
else:
    print("The film does not fit.")
