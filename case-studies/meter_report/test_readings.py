"""
Test the rows of the meter file, right and wrong ones.
"""

import datetime
import pathlib
import tempfile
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

    def test_bad_row_gives_a_message(self) -> None:
        # read a file with a good row and a bad row
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "meter.csv"
            text = "day,kwh\n2027-01-31,1345\n2027-03-15,17x5\n"
            path.write_text(text, encoding="utf-8")
            all_readings, problems = readings.read_readings(path)

        # the good row must be the only reading
        reading = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
        self.assertEqual(all_readings, [reading])

        # the message must name the third line of the file
        problem = "line 3: invalid literal for int() with base 10: '17x5'"
        self.assertEqual(problems, [problem])
