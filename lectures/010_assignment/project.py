# count the hours booked on a project, none at the start
booked_hours = 0

# add the first booking, the new value is the old value and 3 more
booked_hours = booked_hours + 3
print("Hours booked after the first booking:")
print(booked_hours)

# add the second booking, += is the short form
booked_hours += 3
print("Hours booked after the second booking:")
print(booked_hours)

# add the third booking, it is a shorter one
booked_hours += 2
print("Hours booked after the third booking:")
print(booked_hours)
