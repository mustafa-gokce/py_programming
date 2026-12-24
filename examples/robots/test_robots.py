import unittest

import robots


class TestRobots(unittest.TestCase):
    def test_work(self) -> None:
        carrier = robots.Robot("R1")
        self.assertEqual(carrier.work(), "R1 carries a box")

    def test_override(self) -> None:
        cleaner = robots.CleaningRobot(name="C1", room="kitchen")
        self.assertEqual(cleaner.work(), "C1 cleans the kitchen")

    def test_clean_battery(self) -> None:
        cleaner = robots.CleaningRobot(name="C1", room="kitchen")
        cleaner.work()
        self.assertEqual(cleaner.battery.percent, 80)

    def test_super_init(self) -> None:
        cleaner = robots.CleaningRobot(name="C1", room="kitchen")
        self.assertEqual(cleaner.report(), "C1: battery 100 %")
