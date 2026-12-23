SECONDS_PER_MINUTE = 60  # splits a duration into minutes and seconds

# ask for the size of the file and the speed of the connection
file_size = int(input("File size in megabytes: "))
speed = int(input("Megabytes per second: "))

# calculate the full seconds, then split them into minutes
total_seconds = file_size // speed
minutes = total_seconds // SECONDS_PER_MINUTE
seconds = total_seconds % SECONDS_PER_MINUTE

# show the time in the units that we use every day
print(f"Download time: {minutes} minutes and {seconds} seconds")
