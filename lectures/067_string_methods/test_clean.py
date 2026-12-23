"""
Test the cleaned names.
"""

import unittest

import clean


class TestClean(unittest.TestCase):
    def test_spaces_at_the_ends_are_removed(self) -> None:
        self.assertEqual(clean.clean_name("  ada lovelace "), "ada lovelace")
        self.assertEqual(clean.clean_name("   "), "")

    def test_capitals_become_small_letters(self) -> None:
        self.assertEqual(clean.clean_name("aDA LOVELACE"), "ada lovelace")

    def test_two_spaces_become_one(self) -> None:
        self.assertEqual(clean.clean_name("ada  lovelace"), "ada lovelace")

    def test_empty_string_stays_empty(self) -> None:
        self.assertEqual(clean.clean_name(""), "")
