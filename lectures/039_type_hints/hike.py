def get_return_trip(kilometres: int) -> int:
    return kilometres * 2


# ask for one way, input gives a string and no hint changes it
one_way = int(input("Kilometres one way: "))
print(f"Return trip: {get_return_trip(one_way)} km")
