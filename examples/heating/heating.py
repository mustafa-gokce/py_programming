START_HOUR = 6
END_HOUR = 22

# input returns a string, only the hour has to be a number
hour = int(input("Hour of the day, from 0 to 23: "))
home_answer = input("Is somebody at home (y/n)? ")
window_answer = input("Is a window open (y/n)? ")

# or needs only one true side, so a capital Y means yes, too
is_somebody_home = home_answer == "y" or home_answer == "Y"
is_window_open = window_answer == "y" or window_answer == "Y"

# the start hour belongs to the range, the end hour does not
is_heating_time = START_HOUR <= hour < END_HOUR

# and needs every part to be true
if is_heating_time and is_somebody_home and not is_window_open:
    print("The heating is on.")
else:
    print("The heating is off.")

# one of the two reasons is enough for the hint
if not is_somebody_home or is_window_open:
    print("Hint: the heating needs somebody at home and closed windows.")
