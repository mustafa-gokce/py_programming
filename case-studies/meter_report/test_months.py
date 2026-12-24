"""
Test the consumption of the months.
"""

import datetime
import unittest

import months
import readings


class TestMonths(unittest.TestCase):
    """
    Monthly consumption test fixture.
    """

    def test_later_month_gets_the_units(self) -> None:
        january = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
        february = readings.Reading(day=datetime.date(2027, 2, 28), value=1640)
        self.assertEqual(months.get_months([january, february]), {"2027-02": 295})

    def test_two_readings_are_added_up(self) -> None:
        january = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
        middle = readings.Reading(day=datetime.date(2027, 2, 14), value=1510)
        end = readings.Reading(day=datetime.date(2027, 2, 28), value=1640)
        self.assertEqual(months.get_months([january, middle, end]), {"2027-02": 295})
