"""
Test the comparison of two price lists.
"""

import unittest

import prices

# name, category and price of three products
ROWS = (
    ("copy paper", "paper", "4.20"),
    ("envelopes", "paper", "3.10"),
    ("toner", "printer", "38.50"),
)


class TestPrices(unittest.TestCase):
    """
    Price lists test fixture.
    """

    def test_each_name_has_its_price(self) -> None:
        product_prices = {"copy paper": 4.2, "envelopes": 3.1, "toner": 38.5}
        self.assertEqual(prices.get_prices(ROWS), product_prices)

    def test_each_category_comes_once(self) -> None:
        self.assertEqual(prices.get_categories(ROWS), {"paper", "printer"})

    def test_common_products_get_the_lower_price(self) -> None:
        # prepare two price lists, two products are in both
        first_prices = {"copy paper": 4.2, "envelopes": 3.1, "toner": 38.5}
        second_prices = {"copy paper": 3.9, "stapler": 7.8, "toner": 41.0}

        # expect the lower price of these two
        lowest_prices = prices.get_lowest(
            first_prices=first_prices,
            second_prices=second_prices,
        )
        self.assertEqual(lowest_prices, {"copy paper": 3.9, "toner": 38.5})

    def test_empty_list_gives_empty_collections(self) -> None:
        self.assertEqual(prices.get_prices(()), {})
        self.assertEqual(prices.get_categories(()), set())
