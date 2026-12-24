"""
Test that no move and no undo loses a file.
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
            moves = [first_move, second_move]
            mover.apply(moves=moves, log_path=folder / plan.LOG_NAME)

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

    def test_undo_brings_all_files_back_and_empties_the_log(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a photo and a note
            folder = pathlib.Path(directory)
            first_path = folder / "beach.jpg"
            first_path.write_text("photo\n", encoding="utf-8")
            second_path = folder / "notes.txt"
            second_path.write_text("call the bank\n", encoding="utf-8")

            # sort both files and move them back
            log_path = folder / plan.LOG_NAME
            mover.apply(moves=plan.create_plan(folder), log_path=log_path)
            self.assertEqual(mover.undo(log_path), 2)

            # both files must be back, and the log must be empty
            self.assertEqual(first_path.read_text(encoding="utf-8"), "photo\n")
            self.assertEqual(second_path.read_text(encoding="utf-8"), "call the bank\n")
            self.assertEqual(log_path.read_text(encoding="utf-8"), "[]")

    def test_undo_keeps_a_new_file_at_the_old_place(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # sort a file
            folder = pathlib.Path(directory)
            path = folder / "notes.txt"
            path.write_text("old notes\n", encoding="utf-8")
            log_path = folder / plan.LOG_NAME
            mover.apply(moves=plan.create_plan(folder), log_path=log_path)

            # write a new file with the old name
            path.write_text("new notes\n", encoding="utf-8")

            # move the old file back, the number of files is not needed here
            _ = mover.undo(log_path)

            # both texts must be there, the old file has a number
            numbered_path = folder / "notes-2.txt"
            self.assertEqual(path.read_text(encoding="utf-8"), "new notes\n")
            self.assertEqual(numbered_path.read_text(encoding="utf-8"), "old notes\n")

    def test_undo_leaves_out_a_file_that_is_gone(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # move a file
            folder = pathlib.Path(directory)
            path = folder / "notes.txt"
            path.write_text("call the bank\n", encoding="utf-8")
            target = folder / "documents" / "notes.txt"
            log_path = folder / plan.LOG_NAME
            mover.apply(moves=[plan.Move(source=path, target=target)], log_path=log_path)

            # delete it and expect that no file comes back
            target.unlink()
            self.assertEqual(mover.undo(log_path), 0)

    def test_undo_brings_back_the_files_of_two_runs(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # sort a first file
            folder = pathlib.Path(directory)
            log_path = folder / plan.LOG_NAME
            (folder / "notes.txt").write_text("call the bank\n", encoding="utf-8")
            mover.apply(moves=plan.create_plan(folder), log_path=log_path)

            # sort a second file in a run of its own
            (folder / "shopping.txt").write_text("milk\n", encoding="utf-8")
            mover.apply(moves=plan.create_plan(folder), log_path=log_path)

            # both files must come back
            self.assertEqual(mover.undo(log_path), 2)

    def test_log_is_empty_after_each_undo(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a file
            folder = pathlib.Path(directory)
            (folder / "notes.txt").write_text("call the bank\n", encoding="utf-8")
            log_path = folder / plan.LOG_NAME

            # sort and undo two times, the number of files is not needed here
            for run in range(2):
                with self.subTest(run=run):
                    mover.apply(moves=plan.create_plan(folder), log_path=log_path)
                    _ = mover.undo(log_path)
                    self.assertEqual(log_path.read_text(encoding="utf-8"), "[]")
