import pathlib
import tempfile
import unittest

import store


class TestStore(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_folder = tempfile.TemporaryDirectory()
        self.path = pathlib.Path(self.temporary_folder.name) / "shopping.json"

    def tearDown(self) -> None:
        self.temporary_folder.cleanup()

    def test_add_saves_the_item(self) -> None:
        store.ShoppingList(self.path).add("Milk")
        self.assertEqual(store.ShoppingList(self.path).items, ["Milk"])

    def test_add_keeps_an_item_only_once(self) -> None:
        shopping_list = store.ShoppingList(self.path)
        shopping_list.add("Milk")
        shopping_list.add("Milk")
        self.assertEqual(shopping_list.items, ["Milk"])

    def test_add_keeps_an_item_with_a_space_only_once(self) -> None:
        shopping_list = store.ShoppingList(self.path)
        shopping_list.add("Milk")
        shopping_list.add("Milk ")
        self.assertEqual(shopping_list.items, ["Milk"])

    def test_remove_saves_the_list(self) -> None:
        shopping_list = store.ShoppingList(self.path)
        shopping_list.add("Milk")
        shopping_list.add("Bread")
        shopping_list.remove("Milk")
        self.assertEqual(store.ShoppingList(self.path).items, ["Bread"])

    def test_remove_ignores_an_item_that_is_gone(self) -> None:
        shopping_list = store.ShoppingList(self.path)
        shopping_list.add("Milk")
        shopping_list.remove("Bread")
        self.assertEqual(shopping_list.items, ["Milk"])
