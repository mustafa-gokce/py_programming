import pathlib
import tempfile
import unittest

import mover
import plan


class TestMover(unittest.TestCase):
    def test_apply_keeps_both_files_of_the_same_name(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            first = pathlib.Path(folder) / "beach.jpg"
            first.write_text("first photo\n", encoding="utf-8")
            second = pathlib.Path(folder) / "phone" / "beach.jpg"
            second.parent.mkdir()
            second.write_text("second photo\n", encoding="utf-8")
            target = pathlib.Path(folder) / "pictures" / "2026-03" / "beach.jpg"

            # both files are planned to go to the same place
            moves = [plan.Move(source=first, target=target), plan.Move(source=second, target=target)]
            mover.apply(moves=moves, log_path=pathlib.Path(folder) / plan.LOG_NAME)
            self.assertEqual(target.read_text(encoding="utf-8"), "first photo\n")
            self.assertEqual((target.parent / "beach-2.jpg").read_text(encoding="utf-8"), "second photo\n")

    def test_get_free_path_counts_until_a_name_is_free(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            target = pathlib.Path(folder) / "beach.jpg"
            target.write_text("first photo\n", encoding="utf-8")
            (pathlib.Path(folder) / "beach-2.jpg").write_text("second photo\n", encoding="utf-8")
            self.assertEqual(mover.get_free_path(target), pathlib.Path(folder) / "beach-3.jpg")

    def test_undo_brings_all_files_back_and_empties_the_log(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            first = pathlib.Path(folder) / "beach.jpg"
            first.write_text("photo\n", encoding="utf-8")
            second = pathlib.Path(folder) / "notes.txt"
            second.write_text("call the bank\n", encoding="utf-8")
            log_path = pathlib.Path(folder) / plan.LOG_NAME
            mover.apply(moves=plan.make_plan(pathlib.Path(folder)), log_path=log_path)
            self.assertEqual(mover.undo(log_path), 2)
            self.assertEqual(first.read_text(encoding="utf-8"), "photo\n")
            self.assertEqual(second.read_text(encoding="utf-8"), "call the bank\n")
            self.assertEqual(log_path.read_text(encoding="utf-8"), "[]")

    def test_undo_keeps_a_new_file_at_the_old_place(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "notes.txt"
            path.write_text("old notes\n", encoding="utf-8")
            log_path = pathlib.Path(folder) / plan.LOG_NAME
            mover.apply(moves=plan.make_plan(pathlib.Path(folder)), log_path=log_path)
            path.write_text("new notes\n", encoding="utf-8")
            mover.undo(log_path)
            self.assertEqual(path.read_text(encoding="utf-8"), "new notes\n")
            self.assertEqual((path.parent / "notes-2.txt").read_text(encoding="utf-8"), "old notes\n")

    def test_undo_leaves_out_a_file_that_is_gone(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "notes.txt"
            path.write_text("call the bank\n", encoding="utf-8")
            target = pathlib.Path(folder) / "documents" / "notes.txt"
            log_path = pathlib.Path(folder) / plan.LOG_NAME
            mover.apply(moves=[plan.Move(source=path, target=target)], log_path=log_path)
            target.unlink()
            self.assertEqual(mover.undo(log_path), 0)

    def test_undo_brings_back_the_files_of_two_runs(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            log_path = pathlib.Path(folder) / plan.LOG_NAME
            (pathlib.Path(folder) / "notes.txt").write_text("call the bank\n", encoding="utf-8")
            mover.apply(moves=plan.make_plan(pathlib.Path(folder)), log_path=log_path)
            (pathlib.Path(folder) / "shopping.txt").write_text("milk\n", encoding="utf-8")
            mover.apply(moves=plan.make_plan(pathlib.Path(folder)), log_path=log_path)
            self.assertEqual(mover.undo(log_path), 2)

    def test_log_is_empty_after_each_undo(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            (pathlib.Path(folder) / "notes.txt").write_text("call the bank\n", encoding="utf-8")
            log_path = pathlib.Path(folder) / plan.LOG_NAME
            for _ in range(2):
                mover.apply(moves=plan.make_plan(pathlib.Path(folder)), log_path=log_path)
                mover.undo(log_path)
                self.assertEqual(log_path.read_text(encoding="utf-8"), "[]")
