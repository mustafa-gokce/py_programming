"""
Test the lines of the packing list, right and wrong ones.
"""

import unittest

import items


class TestItems(unittest.TestCase):
    def test_name_may_have_two_words(self) -> None:
        self.assertEqual(items.parse_item("3 warm socks"), (3, "warm socks"))

    def test_two_words_are_enough(self) -> None:
        self.assertEqual(items.parse_item("1 passport"), (1, "passport"))

    def test_missing_name_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            items.parse_item("3")

    def test_word_as_count_is_refused(self) -> None:
        with self.assertRaises(ValueError) as caught:
            items.parse_item("three socks")
        self.assertEqual(str(caught.exception), items.COUNT_MESSAGE)
