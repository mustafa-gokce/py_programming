import unittest

import items


class TestItems(unittest.TestCase):
    def test_item(self) -> None:
        self.assertEqual(items.parse_item("3 warm socks"), (3, "warm socks"))

    def test_two_words(self) -> None:
        self.assertEqual(items.parse_item("1 passport"), (1, "passport"))

    def test_no_name(self) -> None:
        with self.assertRaises(ValueError):
            items.parse_item("3")

    def test_word_as_count(self) -> None:
        with self.assertRaises(ValueError) as caught:
            items.parse_item("three socks")
        self.assertIn("must be a number", str(caught.exception))
