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

    def test_bad_charge_is_refused(self) -> None:
        # a charge above the range must be refused
        with self.assertRaises(ValueError):
            battery.Battery(120)

        # a charge below the range must be refused
        with self.assertRaises(ValueError):
            battery.Battery(-5)

    def test_bad_amount_is_refused(self) -> None:
        # create a battery with less than 80 percent
        small_battery = battery.Battery(70)

        # more than the charge must be refused
        with self.assertRaises(ValueError):
            small_battery.use(80)

        # a negative amount must be refused
        with self.assertRaises(ValueError):
            small_battery.use(-50)

    def test_charge_has_two_limits(self) -> None:
        # charge more than there is room for, a full battery stops at 100
        small_battery = battery.Battery(70)
        small_battery.charge(50)
        self.assertEqual(small_battery.percent, 100)

        # a negative amount must be refused
        with self.assertRaises(ValueError):
            small_battery.charge(-200)

    def test_text_shows_the_charge(self) -> None:
        small_battery = battery.Battery(70)
        self.assertEqual(str(small_battery), "70 %")
