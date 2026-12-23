def show_alarm(sensor: str, times: int) -> None:
    for number in range(1, times + 1):
        print(f"{sensor}: smoke alarm {number} of {times}")
    print("Please check the room.")


# the first argument is assigned to sensor, the second one to times
show_alarm("Cellar", 3)
show_alarm("Kitchen", 1)
