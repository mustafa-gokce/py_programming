"""
Test the shopping list with a file in a temporary folder.
"""

import pathlib
import tempfile
import unittest

import store


class TestStore(unittest.TestCase):
    """
    Shopping list test fixture.
    """

    def setUp(self) -> None:
        self.temporary_folder = tempfile.TemporaryDirectory()  # new for each test

        # file of the list, there is none before the first change
        self.path = pathlib.Path(self.temporary_folder.name) / "shopping.json"

        # load the list, it stays empty without a file
        self.shopping_list = store.ShoppingList(self.path)  # empty in each test
        self.shopping_list.load()

    def tearDown(self) -> None:
        self.temporary_folder.cleanup()

    def test_add_saves_the_item(self) -> None:
        # add one item
        self.shopping_list.add("Milk")

        # a second list must find it in the file
        saved_list = store.ShoppingList(self.path)
        saved_list.load()
        self.assertEqual(saved_list.items, ["Milk"])

    def test_add_keeps_an_item_only_once(self) -> None:
        self.shopping_list.add("Bread")
        self.shopping_list.add("Bread")
        self.assertEqual(self.shopping_list.items, ["Bread"])

    def test_add_keeps_an_item_with_a_space_only_once(self) -> None:
        self.shopping_list.add("Milk")
        self.shopping_list.add("Milk ")
        self.assertEqual(self.shopping_list.items, ["Milk"])

    def test_remove_saves_the_list(self) -> None:
        # add two items and remove the first one
        self.shopping_list.add("Bread")
        self.shopping_list.add("Milk")
        self.shopping_list.remove("Bread")

        # a second list must find only the other one in the file
        saved_list = store.ShoppingList(self.path)
        saved_list.load()
        self.assertEqual(saved_list.items, ["Milk"])

    def test_remove_ignores_an_item_that_is_gone(self) -> None:
        self.shopping_list.add("Eggs")
        self.shopping_list.remove("Bread")
        self.assertEqual(self.shopping_list.items, ["Eggs"])
