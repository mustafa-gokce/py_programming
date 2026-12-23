def show_alarm(sensor: str, alarm_count: int) -> None:
    for number in range(1, alarm_count + 1):
        print(f"{sensor}: smoke alarm {number} of {alarm_count}")
    print("Please check the room.")


# call it for two rooms, first the sensor, then alarm_count
show_alarm("Cellar", 3)
show_alarm("Kitchen", 1)
