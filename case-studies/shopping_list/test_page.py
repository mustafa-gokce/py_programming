"""
Test the page of the shopping list without a server.
"""

import unittest

import page
import settings


class TestPage(unittest.TestCase):
    """
    Shopping page test fixture.
    """

    def test_page_begins_with_its_title(self) -> None:
        self.assertIn(f"<h1>{settings.PAGE_TITLE}</h1>", page.get_page([]))

    def test_page_has_a_line_for_each_item(self) -> None:
        text = page.get_page(["Milk", "Bread"])
        rows = page.get_row("Milk") + "\n" + page.get_row("Bread")
        self.assertIn(rows, text)

    def test_form_sends_the_item_with_post(self) -> None:
        text = page.get_page([])
        self.assertIn('<form method="post" action="/add">', text)
        self.assertIn('<input name="item">', text)

    def test_item_is_shown_as_text(self) -> None:
        text = page.get_page(["<b>Milk</b>"])
        self.assertIn("&lt;b&gt;Milk&lt;/b&gt;", text)
        self.assertNotIn("<b>", text)

    def test_row_sends_its_item_to_remove(self) -> None:
        row = page.get_row("Milk")
        self.assertIn('<form method="post" action="/remove">', row)
        self.assertIn('<input type="hidden" name="item" value="Milk">', row)
