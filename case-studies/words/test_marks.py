import unittest

import marks


class TestMarks(unittest.TestCase):
    def test_all_right(self) -> None:
        self.assertEqual(marks.get_marks(secret="lemon", guess="lemon"), "+++++")

    def test_none_right(self) -> None:
        self.assertEqual(marks.get_marks(secret="lemon", guess="chair"), ".....")

    def test_other_positions(self) -> None:
        self.assertEqual(marks.get_marks(secret="lemon", guess="melon"), "?+?++")
