import unittest

import change


class TestChange(unittest.TestCase):
    def test_fifty_cents(self) -> None:
        self.assertEqual(change.get_coins(50), [50])

    def test_seventy_cents(self) -> None:
        self.assertEqual(change.get_coins(70), [50, 20])

    def test_zero_cents(self) -> None:
        self.assertEqual(change.get_coins(0), [])
