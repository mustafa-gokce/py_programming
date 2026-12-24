"""
Test that no move loses a file.
"""

import pathlib
import tempfile
import unittest

import mover
import plan


class TestMover(unittest.TestCase):
    """
    File mover test fixture.
    """

    def test_apply_keeps_both_files_of_the_same_name(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a photo
            folder = pathlib.Path(directory)
            first_path = folder / "beach.jpg"
            first_path.write_text("first photo\n", encoding="utf-8")

            # write a photo with the same name in another folder
            second_path = folder / "phone" / "beach.jpg"
            second_path.parent.mkdir()
            second_path.write_text("second photo\n", encoding="utf-8")

            # move both files to the same place
            target = folder / "pictures" / "2026-03" / "beach.jpg"
            first_move = plan.Move(source=first_path, target=target)
            second_move = plan.Move(source=second_path, target=target)
            mover.apply([first_move, second_move])

            # both texts must be there, the second file has a number
            numbered_path = target.parent / "beach-2.jpg"
            self.assertEqual(target.read_text(encoding="utf-8"), "first photo\n")
            self.assertEqual(numbered_path.read_text(encoding="utf-8"), "second photo\n")

    def test_get_free_path_counts_until_a_name_is_free(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a file with the name and one with the number two
            folder = pathlib.Path(directory)
            target = folder / "beach.jpg"
            target.write_text("first photo\n", encoding="utf-8")
            (folder / "beach-2.jpg").write_text("second photo\n", encoding="utf-8")

            # expect the next number
            self.assertEqual(mover.get_free_path(target), folder / "beach-3.jpg")
