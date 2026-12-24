"""
Test the work and the reports of both kinds of robot.
"""

import unittest

import robots


class TestRobots(unittest.TestCase):
    """
    Robot test fixture.
    """

    def test_robot_carries_a_box(self) -> None:
        carrier = robots.Robot("R1")
        self.assertEqual(carrier.work(), "R1 carries a box")

    def test_cleaner_cleans_a_room(self) -> None:
        cleaner = robots.CleaningRobot(name="C1", room="kitchen")
        self.assertEqual(cleaner.work(), "C1 cleans the kitchen")

    def test_cleaning_takes_charge(self) -> None:
        # create a cleaning robot, its battery is full
        cleaner = robots.CleaningRobot(name="C1", room="kitchen")

        # clean the room, its message is not needed here
        _ = cleaner.work()
        self.assertEqual(cleaner.battery.percent, 80)

    def test_cleaner_starts_full(self) -> None:
        cleaner = robots.CleaningRobot(name="C1", room="kitchen")
        self.assertEqual(cleaner.get_report(), "C1: battery 100 %")
