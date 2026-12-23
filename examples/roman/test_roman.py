import unittest

import roman


class TestRoman(unittest.TestCase):
    def test_one(self) -> None:
        self.assertEqual(roman.get_roman(1), "I")

    def test_three(self) -> None:
        self.assertEqual(roman.get_roman(3), "III")

    def test_four(self) -> None:
        self.assertEqual(roman.get_roman(4), "IV")

    def test_seven(self) -> None:
        self.assertEqual(roman.get_roman(7), "VII")

    def test_nine(self) -> None:
        self.assertEqual(roman.get_roman(9), "IX")

    def test_thirty_nine(self) -> None:
        self.assertEqual(roman.get_roman(39), "XXXIX")
