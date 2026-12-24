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
            mover.apply([plan.Move(source=first, target=target), plan.Move(source=second, target=target)])
            self.assertEqual(target.read_text(encoding="utf-8"), "first photo\n")
            self.assertEqual((target.parent / "beach-2.jpg").read_text(encoding="utf-8"), "second photo\n")

    def test_get_free_path_counts_until_a_name_is_free(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            target = pathlib.Path(folder) / "beach.jpg"
            target.write_text("first photo\n", encoding="utf-8")
            (pathlib.Path(folder) / "beach-2.jpg").write_text("second photo\n", encoding="utf-8")
            self.assertEqual(mover.get_free_path(target), pathlib.Path(folder) / "beach-3.jpg")
