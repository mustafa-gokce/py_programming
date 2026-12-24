"""
Test the new names of the photos, and that no file is lost.
"""

import datetime
import os
import pathlib
import tempfile
import unittest

import rename


def write_photo(folder: pathlib.Path, name: str) -> None:
    """
    Write a small file whose last change was in May 2027.
    """
    path = folder / name
    path.write_text(f"text of {name}\n", encoding="utf-8")

    # set the time of the last change
    seconds = datetime.datetime(year=2027, month=5, day=15, hour=12).timestamp()
    os.utime(path, (seconds, seconds))


class TestRename(unittest.TestCase):
    """
    Photo renamer test fixture.
    """

    def test_new_name_has_month_label_and_number(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a photo
            folder = pathlib.Path(directory)
            write_photo(folder=folder, name="IMG_2031.jpg")

            # expect the month, the label and the first number
            moves = rename.create_plan(folder=folder, label="lake")
            self.assertEqual(len(moves), 1)
            self.assertEqual(moves[0].target, folder / "2027-05 lake 001.jpg")

    def test_photos_are_numbered_in_the_order_of_their_names(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write two photos, the later one first
            folder = pathlib.Path(directory)
            write_photo(folder=folder, name="IMG_2032.jpg")
            write_photo(folder=folder, name="IMG_2031.jpg")

            # expect both in the order of their names
            moves = rename.create_plan(folder=folder, label="lake")
            names = [move.source.name for move in moves]
            self.assertEqual(names, ["IMG_2031.jpg", "IMG_2032.jpg"])

            # expect the numbers in the same order
            targets = [move.target.name for move in moves]
            self.assertEqual(targets, ["2027-05 lake 001.jpg", "2027-05 lake 002.jpg"])

    def test_capital_extension_becomes_lower_case(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a photo with an extension in capital letters
            folder = pathlib.Path(directory)
            write_photo(folder=folder, name="IMG_2033.JPG")

            # expect the extension in small letters
            moves = rename.create_plan(folder=folder, label="lake")
            self.assertEqual(len(moves), 1)
            self.assertEqual(moves[0].target.name, "2027-05 lake 001.jpg")

    def test_other_files_are_left_out(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write files that are no photos of the camera
            folder = pathlib.Path(directory)
            write_photo(folder=folder, name="notes.txt")
            write_photo(folder=folder, name="scan.jpg")
            write_photo(folder=folder, name="IMG_2034.txt")

            # expect an empty plan
            self.assertEqual(rename.create_plan(folder=folder, label="lake"), [])

    def test_create_plan_renames_nothing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a photo
            folder = pathlib.Path(directory)
            write_photo(folder=folder, name="IMG_2031.jpg")

            # plan its new name, the list itself is not needed here
            _ = rename.create_plan(folder=folder, label="lake")

            # the photo must keep its name
            self.assertEqual(list(folder.iterdir()), [folder / "IMG_2031.jpg"])

    def test_a_taken_number_is_left_out(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a photo that has the first number, and one of the camera
            folder = pathlib.Path(directory)
            write_photo(folder=folder, name="2027-05 lake 001.jpg")
            write_photo(folder=folder, name="IMG_2031.jpg")

            # expect the second number for the photo of the camera
            moves = rename.create_plan(folder=folder, label="lake")
            self.assertEqual(len(moves), 1)
            self.assertEqual(moves[0].target.name, "2027-05 lake 002.jpg")

    def test_apply_renames_the_photo(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a photo and rename it
            folder = pathlib.Path(directory)
            write_photo(folder=folder, name="IMG_2031.jpg")
            rename.apply(rename.create_plan(folder=folder, label="lake"))

            # the old name must be gone, and the text must be there
            source = folder / "IMG_2031.jpg"
            target = folder / "2027-05 lake 001.jpg"
            self.assertFalse(expr=source.exists(), msg="the old name is still there")
            self.assertEqual(target.read_text(encoding="utf-8"), "text of IMG_2031.jpg\n")
