import datetime
import pathlib
import tempfile
import unittest

import rides


class TestRides(unittest.TestCase):
    def test_valid_row(self) -> None:
        expected = rides.Ride(day=datetime.date(2027, 1, 9), km=12.5, minutes=40)
        self.assertEqual(rides.parse_row(["2027-01-09", "12.5", "40"]), expected)

    def test_four_columns(self) -> None:
        with self.assertRaises(ValueError):
            rides.parse_row(["2027-02-06", "12", "5", "40"])

    def test_zero_minutes(self) -> None:
        with self.assertRaises(ValueError):
            rides.parse_row(["2027-03-20", "9.5", "0"])

    def test_bad_row(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rides.csv"
            path.write_text("date,km,minutes\n2027-01-09,12.5,40\n2027-02-27,18.5,1h05\n", encoding="utf-8")
            all_rides, problems = rides.read_rides(path)
            expected = rides.Ride(day=datetime.date(2027, 1, 9), km=12.5, minutes=40)
            self.assertEqual(all_rides, [expected])
            self.assertEqual(len(problems), 1)
            self.assertEqual(problems[0][:8], "line 3: ")

    def test_month_totals(self) -> None:
        first = rides.Ride(day=datetime.date(2027, 1, 9), km=12.5, minutes=40)
        second = rides.Ride(day=datetime.date(2027, 1, 23), km=17.5, minutes=50)
        third = rides.Ride(day=datetime.date(2027, 2, 13), km=22.0, minutes=75)
        expected = {"2027-01": (30.0, 90), "2027-02": (22.0, 75)}
        self.assertEqual(rides.get_months([first, second, third]), expected)

    def test_speed(self) -> None:
        self.assertEqual(rides.get_speed(km=30.0, minutes=90), 20.0)
