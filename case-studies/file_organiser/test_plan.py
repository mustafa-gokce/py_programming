"""
Test the type and the month of a file.
"""

import datetime
import os
import pathlib
import tempfile
import unittest

import plan


class TestPlan(unittest.TestCase):
    """
    Move plan test fixture.
    """

    def test_get_kind_finds_a_known_extension(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("invoice.pdf")), "documents")

    def test_get_kind_ignores_capital_letters(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("harbour.JPG")), "pictures")

    def test_get_kind_gives_other_for_an_unknown_extension(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("backup.zip")), "other")

    def test_get_month_reads_the_time_of_the_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a file
            path = pathlib.Path(directory) / "notes.txt"
            path.write_text("call the bank\n", encoding="utf-8")

            # set its last change to May 2026
            seconds = datetime.datetime(year=2026, month=5, day=15, hour=12).timestamp()
            os.utime(path, (seconds, seconds))

            # expect the year and the month
            self.assertEqual(plan.get_month(path), "2026-05")
