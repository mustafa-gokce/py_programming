import datetime
import pathlib
import tempfile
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

    def test_bad_row(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "meter.csv"
            path.write_text("day,kwh\n2027-01-31,1345\n2027-03-15,17x5\n", encoding="utf-8")
            all_readings, problems = readings.read_readings(path)
            expected = readings.Reading(day=datetime.date(2027, 1, 31), value=1345)
            self.assertEqual(all_readings, [expected])
            self.assertEqual(problems, ["line 3: invalid literal for int() with base 10: '17x5'"])
