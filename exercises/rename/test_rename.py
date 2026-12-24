import datetime
import os
import pathlib
import tempfile
import unittest

import rename


def write_photo(folder: str, name: str) -> pathlib.Path:
    """
    Write a small file whose last change was in May 2027.
    """
    path = pathlib.Path(folder) / name
    path.write_text(f"text of {name}\n", encoding="utf-8")
    seconds = datetime.datetime(year=2027, month=5, day=15, hour=12).timestamp()
    os.utime(path, (seconds, seconds))
    return path


class TestRename(unittest.TestCase):
    def test_new_name_has_month_label_and_number(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            write_photo(folder=folder, name="IMG_2031.jpg")
            moves = rename.make_plan(folder=pathlib.Path(folder), label="lake")
            self.assertEqual(moves[0].target, pathlib.Path(folder) / "2027-05 lake 001.jpg")

    def test_photos_are_numbered_in_the_order_of_their_names(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            write_photo(folder=folder, name="IMG_2032.jpg")
            write_photo(folder=folder, name="IMG_2031.jpg")
            moves = rename.make_plan(folder=pathlib.Path(folder), label="lake")
            names = [move.source.name for move in moves]
            self.assertEqual(names, ["IMG_2031.jpg", "IMG_2032.jpg"])
            self.assertEqual(moves[1].target.name, "2027-05 lake 002.jpg")

    def test_capital_extension_becomes_lower_case(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            write_photo(folder=folder, name="IMG_2033.JPG")
            moves = rename.make_plan(folder=pathlib.Path(folder), label="lake")
            self.assertEqual(moves[0].target.name, "2027-05 lake 001.jpg")

    def test_other_files_are_left_out(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            write_photo(folder=folder, name="notes.txt")
            write_photo(folder=folder, name="scan.jpg")
            write_photo(folder=folder, name="IMG_2034.txt")
            self.assertEqual(rename.make_plan(folder=pathlib.Path(folder), label="lake"), [])

    def test_make_plan_renames_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = write_photo(folder=folder, name="IMG_2031.jpg")
            rename.make_plan(folder=pathlib.Path(folder), label="lake")
            self.assertEqual(list(pathlib.Path(folder).iterdir()), [path])

    def test_a_taken_number_is_left_out(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            write_photo(folder=folder, name="2027-05 lake 001.jpg")
            write_photo(folder=folder, name="IMG_2031.jpg")
            moves = rename.make_plan(folder=pathlib.Path(folder), label="lake")
            self.assertEqual(moves[0].target.name, "2027-05 lake 002.jpg")

    def test_apply_renames_the_photo(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = write_photo(folder=folder, name="IMG_2031.jpg")
            rename.apply(rename.make_plan(folder=pathlib.Path(folder), label="lake"))
            target = pathlib.Path(folder) / "2027-05 lake 001.jpg"
            self.assertFalse(expr=path.exists(), msg="the old name is still there")
            self.assertEqual(target.read_text(encoding="utf-8"), "text of IMG_2031.jpg\n")
