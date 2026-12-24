"""
Keep the items of the shopping list, and save them in a file after each change.
"""

import json
import pathlib


class ShoppingList:
    """
    Hold the items of the list, and the path of its file.
    """

    def __init__(self, path: pathlib.Path) -> None:
        self.path = path
        self.items: list[str] = []

        # before the first change there is no file
        if path.exists():
            with open(path, encoding="utf-8") as file:
                self.items = json.load(file)

    def add(self, text: str) -> None:
        """
        Add an item that is not on the list yet, and save the list.
        """
        # spaces at the start and the end are not part of the item
        text = text.strip()

        # an empty field adds nothing
        if text and text not in self.items:
            self.items.append(text)
            self.save()

    def remove(self, text: str) -> None:
        """
        Take an item from the list, and save the list.
        """
        # a page that is out of date can ask for an item that is already gone
        if text in self.items:
            self.items.remove(text)
            self.save()

    def save(self) -> None:
        """
        Write all items into the file.
        """
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(self.items, file)
