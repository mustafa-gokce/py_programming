START_HOUR = 6  # first hour in which the heating may run
END_HOUR = 22  # first hour in which it stays off again

# ask for three facts, only the hour has to be a number
hour = int(input("Hour of the day, from 0 to 23: "))
home_answer = input("Is somebody at home (y/n)? ")
window_answer = input("Is a window open (y/n)? ")

# accept y and Y as yes, one true side is enough for or
somebody_home = home_answer == "y" or home_answer == "Y"
window_open = window_answer == "y" or window_answer == "Y"

# check the hour, the start is in the range and the end is not
heating_allowed = START_HOUR <= hour < END_HOUR

# notify the user, all three parts must be true
if heating_allowed and somebody_home and not window_open:
    print("The heating is on.")
else:
    print("The heating is off.")

# give the user a hint, one of the two reasons is enough, the hour gives none
if not somebody_home or window_open:
    print("Hint: the heating needs somebody at home and closed windows.")
