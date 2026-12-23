"""
Test that a new dish reaches the menu of the caller.
"""

import unittest

import menu


class TestMenu(unittest.TestCase):
    def test_dish_goes_into_the_list_of_the_caller(self) -> None:
        today_menu = ["soup", "pasta"]
        menu.add_dish(menu=today_menu, dish="bread")
        self.assertEqual(today_menu, ["soup", "pasta", "bread"])
