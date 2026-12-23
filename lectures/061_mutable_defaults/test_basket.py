"""
Test the basket with and without a list from the caller.
"""

import unittest

import basket


class TestBasket(unittest.TestCase):
    def test_each_call_without_a_basket_gets_a_new_one(self) -> None:
        self.assertEqual(basket.get_basket("bread"), ["bread"])
        self.assertEqual(basket.get_basket("milk"), ["milk"])

    def test_item_goes_into_the_given_basket(self) -> None:
        first_basket = ["bread"]
        second_basket = basket.get_basket(item="eggs", basket=first_basket)
        self.assertEqual(second_basket, ["bread", "eggs"])
        self.assertEqual(first_basket, ["bread", "eggs"])
