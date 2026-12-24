import datetime
import unittest

import readings


class TestReadings(unittest.TestCase):
    def test_valid_row(self) -> None:
        expected = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
        self.assertEqual(readings.parse_row(["2027-01-31", "1345"]), expected)

    def test_wrong_number(self) -> None:
        with self.assertRaises(ValueError):
            readings.parse_row(["2027-03-15", "17x5"])

    def test_three_columns(self) -> None:
        with self.assertRaises(ValueError):
            readings.parse_row(["2027-04-30", "1", "935"])
