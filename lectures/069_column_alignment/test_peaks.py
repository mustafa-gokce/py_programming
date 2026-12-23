"""
Test the rows of the table with the mountains.
"""

import unittest

import peaks


class TestPeaks(unittest.TestCase):
    def test_row_has_four_columns(self) -> None:
        row = peaks.get_row(place=1, name="Everest", height=8849)
        self.assertEqual(row, "01  Everest       8849    8.85")

    def test_row_is_as_wide_as_the_table(self) -> None:
        row = peaks.get_row(place=10, name="Matterhorn", height=4478)
        self.assertEqual(len(row), peaks.TABLE_WIDTH)
