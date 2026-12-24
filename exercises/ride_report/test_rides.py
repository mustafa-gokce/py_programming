"""
Test the rows of the ride file, the totals of the months and the speed.
"""

import datetime
import pathlib
import tempfile
import unittest

import rides


class TestRides(unittest.TestCase):
    """
    Bike rides test fixture.
    """

    def test_valid_row_is_read(self) -> None:
        ride = rides.Ride(day=datetime.date(2027, 1, 9), kilometres=12.5, minutes=40)
        self.assertEqual(rides.parse_row(["2027-01-09", "12.5", "40"]), ride)

    def test_fourth_value_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            rides.parse_row(["2027-02-06", "12", "5", "40"])

    def test_zero_minutes_are_refused(self) -> None:
        with self.assertRaises(ValueError):
            rides.parse_row(["2027-03-20", "9.5", "0"])

    def test_bad_row_gives_a_message(self) -> None:
        # read a file with a good row and a bad row
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "rides.csv"
            text = "date,km,minutes\n2027-01-09,12.5,40\n2027-02-27,18.5,1h05\n"
            path.write_text(text, encoding="utf-8")
            all_rides, problems = rides.read_rides(path)

        # the good row must be the only ride
        ride = rides.Ride(day=datetime.date(2027, 1, 9), kilometres=12.5, minutes=40)
        self.assertEqual(all_rides, [ride])

        # the message must name the third line of the file
        problem = "line 3: invalid literal for int() with base 10: '1h05'"
        self.assertEqual(problems, [problem])

    def test_months_are_added_up(self) -> None:
        # prepare two rides in January and one in February
        all_rides = [
            rides.Ride(day=datetime.date(2027, 1, 9), kilometres=12.5, minutes=40),
            rides.Ride(day=datetime.date(2027, 1, 23), kilometres=17.5, minutes=50),
            rides.Ride(day=datetime.date(2027, 2, 13), kilometres=22.0, minutes=75),
        ]

        # expect the kilometres and the minutes of each month
        months = {"2027-01": (30.0, 90), "2027-02": (22.0, 75)}
        self.assertEqual(rides.get_months(all_rides), months)

    def test_speed_is_per_hour(self) -> None:
        self.assertEqual(rides.get_speed(kilometres=30.0, minutes=90), 20.0)
