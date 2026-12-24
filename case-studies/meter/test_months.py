import datetime
import unittest

import months
import readings


class TestMonths(unittest.TestCase):
    def test_two_months(self) -> None:
        january = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
        february = readings.Reading(day=datetime.date(2027, 2, 28), value=1640)
        self.assertEqual(months.get_months([january, february]), {"2027-02": 295})

    def test_two_readings_in_one_month(self) -> None:
        january = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
        middle = readings.Reading(day=datetime.date(2027, 2, 14), value=1510)
        end = readings.Reading(day=datetime.date(2027, 2, 28), value=1640)
        self.assertEqual(months.get_months([january, middle, end]), {"2027-02": 295})
