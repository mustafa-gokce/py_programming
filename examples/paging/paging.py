# 17 entries of a list, shown 5 on a page
entries = 17
page_size = 5

# // counts the full pages, % what does not fill a page
full_pages = entries // page_size
entries_left = entries % page_size
print("Full pages:")
print(full_pages)
print("Entries left over:")
print(entries_left)

# a minute has 60 seconds, so the same two signs split a duration
duration = 125
minutes = duration // 60
seconds = duration % 60
print("Full minutes:")
print(minutes)
print("Seconds left over:")
print(seconds)
