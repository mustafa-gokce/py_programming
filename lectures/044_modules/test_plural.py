"""
Test the texts with the word for one and for many.
"""

import unittest

import plural


class TestPlural(unittest.TestCase):
    def test_one_file_takes_the_word_for_one(self) -> None:
        self.assertEqual(plural.get_text(count=1, one="file", many="files"), "1 file")

    def test_three_files_take_the_word_for_many(self) -> None:
        self.assertEqual(plural.get_text(count=3, one="file", many="files"), "3 files")

    def test_zero_files_take_the_word_for_many(self) -> None:
        self.assertEqual(plural.get_text(count=0, one="file", many="files"), "0 files")
