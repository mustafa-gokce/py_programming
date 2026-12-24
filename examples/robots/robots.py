"""
Build a cleaning robot on top of a simple robot.
"""

import battery


class Robot:
    """
    A robot with a name and a battery.
    """

    def __init__(self, name: str) -> None:
        self.name = name
        self.battery = battery.Battery(100)

    def report(self) -> str:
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
        Get the message for emptying the dust box.
        """
        return f"{self.name} empties its dust box"


def main() -> None:
    """
    Create one robot of each class and use their methods.
    """
    carrier = Robot("R1")
    cleaner = CleaningRobot("C1")
    print(carrier.report())
    print(cleaner.report())
    print(cleaner.empty_box())


if __name__ == "__main__":
    main()
