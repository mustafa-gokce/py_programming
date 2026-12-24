"""
Test the coins, also for an amount that is one coin.
"""

import unittest

import change


class TestChange(unittest.TestCase):
    def test_fifty_cents_are_one_coin(self) -> None:
        self.assertEqual(change.get_coins(50), [50])

    def test_seventy_cents_are_two_coins(self) -> None:
        self.assertEqual(change.get_coins(70), [50, 20])

    def test_zero_cents_are_no_coins(self) -> None:
        self.assertEqual(change.get_coins(0), [])
