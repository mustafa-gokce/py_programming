def get_return_trip(kilometres: int) -> int:
    return kilometres * 2


# input gives a string, and the hint does not make a number of it
one_way = int(input("Kilometres one way: "))
print(f"Return trip: {get_return_trip(one_way)} km")
