"""
Keep the items of the shopping list, and save them in a file after each change.
"""

import json
import pathlib


class ShoppingList:
    """
    Shopping list that is kept in a file.
    """

    def __init__(self, path: pathlib.Path) -> None:
        """
        Create an empty list, its method load reads the file.
        """
        self._path = path  # file of the list
        self.items: list[str] = []  # in the order in which they were added

    def load(self) -> None:
        """
        Load the items from the file, without a file the list stays empty.
        """
        # the file must exist, there is none before the first change
        if not self._path.exists():
            return

        # read all items
        with open(self._path, encoding="utf-8") as file:
            self.items = json.load(file)

    def add(self, text: str) -> None:
        """
        Add an item that is not on the list yet, and save the list.
        """
        # the item must not be empty, the spaces at both ends are no part of it
        item = text.strip()
        if not item:
            return

        # the item must not be on the list yet
        if item in self.items:
            return

        # add the item
        self.items.append(item)
        self._save()

    def remove(self, item: str) -> None:
        """
        Remove an item from the list, and save the list.
        """
        # the item must be on the list, an old page can ask for one that is gone
        if item not in self.items:
            return

        # remove the item
        self.items.remove(item)
        self._save()

    def _save(self) -> None:
        """
        Save all items in the file.
        """
        with open(self._path, "w", encoding="utf-8") as file:
            json.dump(self.items, file)
