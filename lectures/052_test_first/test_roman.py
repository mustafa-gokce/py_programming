"""
Test the Roman numerals, one test for each new rule.
"""

import unittest

import roman


class TestRoman(unittest.TestCase):
    def test_one_is_the_letter_i(self) -> None:
        self.assertEqual(roman.get_roman(1), "I")

    def test_three_repeats_the_letter_i(self) -> None:
        self.assertEqual(roman.get_roman(3), "III")

    def test_four_is_one_before_five(self) -> None:
        self.assertEqual(roman.get_roman(4), "IV")

    def test_seven_is_five_and_two_ones(self) -> None:
        self.assertEqual(roman.get_roman(7), "VII")

    def test_nine_is_one_before_ten(self) -> None:
        self.assertEqual(roman.get_roman(9), "IX")

    def test_thirty_nine_begins_with_three_tens(self) -> None:
        self.assertEqual(roman.get_roman(39), "XXXIX")
