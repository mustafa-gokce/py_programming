import unittest

import page


class TestPage(unittest.TestCase):
    def test_page_has_a_line_for_each_item(self) -> None:
        text = page.get_page(["Milk", "Bread"])
        self.assertIn("<li>Milk</li>\n        <li>Bread</li>", text)

    def test_form_sends_the_item_with_post(self) -> None:
        text = page.get_page([])
        self.assertIn('<form method="post" action="/add">\n        <input name="item">', text)

    def test_item_is_shown_as_text(self) -> None:
        text = page.get_page(["<b>Milk</b>"])
        self.assertIn("<li>&lt;b&gt;Milk&lt;/b&gt;</li>", text)
