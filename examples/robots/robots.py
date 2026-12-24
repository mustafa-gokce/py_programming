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
        self.name = name
        self.battery = battery.Battery(100)

    def work(self) -> str:
        """
        Carry a box and get the message about it.
        """
        self.battery.use(CARRY_PERCENT)
        return f"{self.name} carries a box"

    def report(self) -> str:
        """
        Get the name of the robot and how full its battery is.
        """
        return f"{self.name}: battery {self.battery}"


class CleaningRobot(Robot):
    """
    A robot that cleans one room and has a dust box.
    """

    def __init__(self, name: str, room: str) -> None:
        super().__init__(name)
        self.room = room

    def work(self) -> str:
        """
        Clean the room and get the message about it.
        """
        self.battery.use(CLEAN_PERCENT)
        return f"{self.name} cleans the {self.room}"

    def empty_box(self) -> str:
        """
        Get the message for emptying the dust box.
        """
        return f"{self.name} empties its dust box"


def main() -> None:
    """
    Create one robot of each class and use their methods.
    """
    carrier = Robot("R1")
    cleaner = CleaningRobot(name="C1", room="kitchen")
    print(carrier.work())
    print(cleaner.work())
    print(carrier.report())
    print(cleaner.report())
    print(cleaner.empty_box())


if __name__ == "__main__":
    main()
