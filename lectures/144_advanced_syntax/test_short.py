"""
Test the price of a product and both forms of the delivery fee.
"""

import unittest

import short

FEES = ((29.5, 4.5), (30.0, 0.0), (42.0, 0.0))  # total of an order and its fee


class TestShort(unittest.TestCase):
    """
    Short forms test fixture.
    """

    def test_price_is_the_second_value(self) -> None:
        self.assertAlmostEqual(short.get_price(("apples", 3.2)), 3.2)

    def test_both_forms_give_the_right_fee(self) -> None:
        for total, fee in FEES:
            with self.subTest(total=total):
                self.assertAlmostEqual(short.get_fee(total), fee)
                self.assertAlmostEqual(short.get_short_fee(total), fee)
