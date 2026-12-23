"""
Test the date of the boarding card.
"""

import unittest

import boarding


class TestBoarding(unittest.TestCase):
    def test_card_date_starts_with_the_day(self) -> None:
        self.assertEqual(boarding.get_card_date("2027-05-14"), "14.05.2027")
