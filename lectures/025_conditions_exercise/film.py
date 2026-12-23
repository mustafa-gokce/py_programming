BREAK_MINUTES = 15  # length of one break

# ask for both durations, the calculation needs numbers
film_minutes = int(input("Film length in minutes: "))
available_minutes = int(input("Available time in minutes: "))

# check the film with its break first, <= allows an exact fit
if film_minutes + BREAK_MINUTES <= available_minutes:
    print("The film fits, with a break.")
elif film_minutes <= available_minutes:
    print("The film fits, but only without a break.")
else:
    print("The film does not fit.")
