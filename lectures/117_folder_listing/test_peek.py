"""
Test the count of the file extensions and the line of each path.
"""

import pathlib
import tempfile
import unittest

import peek

FILE_NAMES = ("beach.jpg", "harbour.jpg", "notes.txt")  # files in the test folder


class TestPeek(unittest.TestCase):
    """
    Folder listing test fixture.
    """

    def test_get_extensions_counts_files_and_no_folders(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            # write three small files
            path = pathlib.Path(folder)
            for name in FILE_NAMES:
                (path / name).write_text("trip\n", encoding="utf-8")

            # create a folder beside them, it must not be counted
            (path / "maps").mkdir()

            # expect the number of files for each extension
            self.assertEqual(peek.get_extensions(path), {".jpg": 2, ".txt": 1})

    def test_get_line_tells_a_folder_from_a_file(self) -> None:
        # a folder must have only its name
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder)
            self.assertEqual(peek.get_line(path), f"folder  {path.name}")

        # a file must have the parts of its path
        line = peek.get_line(pathlib.Path("trip/list.txt"))
        self.assertEqual(line, "file    list.txt: stem list, suffix .txt, parent trip")
