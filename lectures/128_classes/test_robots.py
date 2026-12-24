"""
Test the work and the reports of both kinds of robot.
"""

import unittest

import robots


class TestRobots(unittest.TestCase):
    """
    Robot test fixture.
    """

    def setUp(self) -> None:
        # create a cleaning robot, its battery is full
        self.cleaner = robots.CleaningRobot(name="C1", room="kitchen")

    def test_robot_carries_a_box(self) -> None:
        carrier = robots.Robot("R1")
        self.assertEqual(carrier.work(), "R1 carries a box")

    def test_cleaner_cleans_a_room(self) -> None:
        self.assertEqual(self.cleaner.work(), "C1 cleans the kitchen")

    def test_cleaning_takes_charge(self) -> None:
        # clean the room, its message is not needed here
        _ = self.cleaner.work()
        self.assertEqual(self.cleaner.battery.percent, 80)

    def test_cleaner_starts_full(self) -> None:
        self.assertEqual(self.cleaner.get_report(), "C1: battery 100 %")
