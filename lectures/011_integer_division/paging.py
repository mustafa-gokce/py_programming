# set the length of a list and the size of a page
entries = 17
page_size = 5

# split the list, // counts the full pages and % the rest
full_pages = entries // page_size
entries_left = entries % page_size
print("Full pages:")
print(full_pages)
print("Entries left over:")
print(entries_left)

# split a duration in the same way, a minute has 60 seconds
duration = 125
minutes = duration // 60
seconds = duration % 60
print("Full minutes:")
print(minutes)
print("Seconds left over:")
print(seconds)
