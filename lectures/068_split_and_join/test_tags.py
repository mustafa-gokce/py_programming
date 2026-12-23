"""
Test the two directions, from a line to its tags and back.
"""

import unittest

import tags


class TestTags(unittest.TestCase):
    def test_spaces_around_tags_are_removed(self) -> None:
        self.assertEqual(tags.split_tags("red, big ,old"), ["red", "big", "old"])

    def test_empty_parts_are_left_out(self) -> None:
        self.assertEqual(tags.split_tags("red,, ,old,"), ["red", "old"])

    def test_empty_string_has_no_tags(self) -> None:
        self.assertEqual(tags.split_tags(""), [])

    def test_tags_are_joined_with_commas(self) -> None:
        self.assertEqual(tags.join_tags(["red", "big", "old"]), "red, big, old")

    def test_no_tags_give_an_empty_string(self) -> None:
        self.assertEqual(tags.join_tags([]), "")
