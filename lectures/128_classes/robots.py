"""
Build a cleaning robot on top of a simple robot.
"""

import battery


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

    def get_report(self) -> str:
        """
        Get the name of the robot and how full its battery is.
        """
        return f"{self.name}: battery {self.battery}"


class CleaningRobot(Robot):
    """
    A robot that also has a dust box.
    """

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
    cleaner = CleaningRobot("C1")

    # notify the user about the batteries, both reports come from the class Robot
    print(carrier.get_report())
    print(cleaner.get_report())

    # notify the user about the dust box, only a cleaning robot has one
    print(cleaner.empty_box())


if __name__ == "__main__":
    main()
