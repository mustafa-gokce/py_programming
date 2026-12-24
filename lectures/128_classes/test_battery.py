"""
Test the charge of a battery.
"""

import unittest

import battery


class TestBattery(unittest.TestCase):
    """
    Battery test fixture.
    """

    def test_use_takes_charge_out(self) -> None:
        small_battery = battery.Battery(70)
        small_battery.use(20)
        self.assertEqual(small_battery.percent, 50)

    def test_charge_adds_percent(self) -> None:
        small_battery = battery.Battery(70)
        small_battery.charge(20)
        self.assertEqual(small_battery.percent, 90)

    def test_two_objects_are_apart(self) -> None:
        small_battery = battery.Battery(70)
        large_battery = battery.Battery(40)
        small_battery.use(20)
        self.assertEqual(large_battery.percent, 40)
