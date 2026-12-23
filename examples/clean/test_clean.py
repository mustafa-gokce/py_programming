import unittest

import clean


class TestClean(unittest.TestCase):
    def test_spaces_at_the_ends(self) -> None:
        self.assertEqual(clean.clean_name("  ada lovelace "), "ada lovelace")
        self.assertEqual(clean.clean_name("   "), "")

    def test_capitals(self) -> None:
        self.assertEqual(clean.clean_name("aDA LOVELACE"), "ada lovelace")

    def test_two_spaces(self) -> None:
        self.assertEqual(clean.clean_name("ada  lovelace"), "ada lovelace")

    def test_empty_string(self) -> None:
        self.assertEqual(clean.clean_name(""), "")
