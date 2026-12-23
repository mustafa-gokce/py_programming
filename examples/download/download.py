# input: the size of the file and the speed of the connection
file_size = int(input("File size in megabytes: "))
speed = int(input("Megabytes per second: "))

# calculation: the full seconds, split into minutes and seconds
total_seconds = file_size // speed
minutes = total_seconds // 60
seconds = total_seconds % 60

# output: the time in the units that we use every day
print(f"Download time: {minutes} minutes and {seconds} seconds")
