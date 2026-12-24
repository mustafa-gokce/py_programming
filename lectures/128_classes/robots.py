"""
Build a cleaning robot on top of a simple robot.
"""

import battery

CARRY_PERCENT = 10  # what carrying a box takes out of the battery
CLEAN_PERCENT = 20  # what cleaning a room takes out of the battery


class Robot:
    """
    A robot with a name and a battery.
    """

    def __init__(self, name: str) -> None:
        """
        Create a robot with a name and a full battery.
        """
        self.name = name  # starts each message of the robot
        self.battery = battery.Battery(battery.MAXIMUM_PERCENT)  # full at the start

    def work(self) -> str:
        """
        Carry a box and get the message about it.
        """
        self.battery.use(CARRY_PERCENT)

        # expose the message
        return f"{self.name} carries a box"

    def get_report(self) -> str:
        """
        Get the name of the robot and how full its battery is.
        """
        return f"{self.name}: battery {self.battery}"


class CleaningRobot(Robot):
    """
    A robot that cleans one room and has a dust box.
    """

    def __init__(self, name: str, room: str) -> None:
        """
        Create a robot with a name and the room that it cleans.
        """
        super().__init__(name)
        self._room = room  # the only room that it cleans

    def work(self) -> str:
        """
        Clean the room and get the message about it.
        """
        self.battery.use(CLEAN_PERCENT)

        # expose the message
        return f"{self.name} cleans the {self._room}"

    def empty_box(self) -> str:
        """
        Empty the dust box and get the message about it.
        """
        return f"{self.name} empties its dust box"


def main() -> None:
    """
    Create one robot of each class and use their methods.
    """
    carrier = Robot("R1")
    cleaner = CleaningRobot(name="C1", room="kitchen")

    # notify the user about the work, each class has its own
    print(carrier.work())
    print(cleaner.work())

    # notify the user about the batteries, both reports come from the class Robot
    print(carrier.get_report())
    print(cleaner.get_report())

    # notify the user about the dust box, only a cleaning robot has one
    print(cleaner.empty_box())


if __name__ == "__main__":
    main()
