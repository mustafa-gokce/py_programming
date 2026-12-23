import unittest

import tags


class TestTags(unittest.TestCase):
    def test_spaces_around_tags(self) -> None:
        self.assertEqual(tags.split_tags("red, big ,old"), ["red", "big", "old"])

    def test_empty_parts(self) -> None:
        self.assertEqual(tags.split_tags("red,, ,old,"), ["red", "old"])

    def test_empty_string(self) -> None:
        self.assertEqual(tags.split_tags(""), [])

    def test_join(self) -> None:
        self.assertEqual(tags.join_tags(["red", "big", "old"]), "red, big, old")

    def test_join_no_tags(self) -> None:
        self.assertEqual(tags.join_tags([]), "")
