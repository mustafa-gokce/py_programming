import unittest

import page


class TestPage(unittest.TestCase):
    def test_page_has_a_line_for_each_item(self) -> None:
        text = page.get_page(["Milk", "Bread"])
        self.assertIn("<li>Milk</li>\n        <li>Bread</li>", text)

    def test_item_is_shown_as_text(self) -> None:
        text = page.get_page(["<b>Milk</b>"])
        self.assertIn("<li>&lt;b&gt;Milk&lt;/b&gt;</li>", text)
