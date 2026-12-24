"""
Test the marks for a guess.
"""

import unittest

import marks


class TestMarks(unittest.TestCase):
    def test_all_right_letters_get_plus_signs(self) -> None:
        self.assertEqual(marks.get_marks(secret="lemon", guess="lemon"), "+++++")

    def test_no_common_letter_gives_only_dots(self) -> None:
        self.assertEqual(marks.get_marks(secret="lemon", guess="chair"), ".....")

    def test_other_positions_get_question_marks(self) -> None:
        self.assertEqual(marks.get_marks(secret="lemon", guess="melon"), "?+?++")

    def test_letter_is_used_only_once(self) -> None:
        self.assertEqual(marks.get_marks(secret="lemon", guess="eerie"), ".+...")
        self.assertEqual(marks.get_marks(secret="river", guess="robot"), "+....")
