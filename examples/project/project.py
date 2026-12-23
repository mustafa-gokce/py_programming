# the working hours booked on a project, none at the start
booked = 0

# the first booking: the new value is the old value and 3 more
booked = booked + 3
print("Hours booked after the first booking:")
print(booked)

# the second booking adds 3 hours too, written in the short form
booked += 3
print("Hours booked after the second booking:")
print(booked)

# the third booking is a shorter one
booked += 2
print("Hours booked after the third booking:")
print(booked)
