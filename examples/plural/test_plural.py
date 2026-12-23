import unittest

import plural


class TestPlural(unittest.TestCase):
    def test_one(self) -> None:
        self.assertEqual(plural.get_text(count=1, one="file", many="files"), "1 file")

    def test_many(self) -> None:
        self.assertEqual(plural.get_text(count=3, one="file", many="files"), "3 files")

    def test_none(self) -> None:
        self.assertEqual(plural.get_text(count=0, one="file", many="files"), "0 files")
