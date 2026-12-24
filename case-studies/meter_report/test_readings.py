"""
Test the rows of the meter file, right and wrong ones.
"""

import datetime
import unittest

import readings


class TestReadings(unittest.TestCase):
    """
    Meter readings test fixture.
    """

    def test_valid_row_is_read(self) -> None:
        reading = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
        self.assertEqual(readings.parse_row(["2027-01-31", "1345"]), reading)

    def test_wrong_number_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            readings.parse_row(["2027-03-15", "17x5"])

    def test_third_value_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            readings.parse_row(["2027-04-30", "1", "935"])
