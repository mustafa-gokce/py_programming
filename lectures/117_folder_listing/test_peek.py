"""
Test the count of the file extensions, and the line of each path with its facts.
"""

import datetime
import os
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

    def test_get_facts_shows_month_and_size(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            # write a file of six bytes
            path = pathlib.Path(folder) / "list.txt"
            path.write_text("bread\n", encoding="utf-8", newline="")

            # set its last change to March 2026
            seconds = datetime.datetime(year=2026, month=3, day=15, hour=12).timestamp()
            os.utime(path, (seconds, seconds))

            # expect the month and the size
            self.assertEqual(peek.get_facts(path), "2026-03    6 bytes")

    def test_get_line_tells_a_folder_from_a_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            # write a small file
            folder_path = pathlib.Path(folder)
            path = folder_path / "list.txt"
            path.write_text("bread\n", encoding="utf-8")

            # a folder must have only its name, a file its facts too
            line = f"file    list.txt     {peek.get_facts(path)}"
            self.assertEqual(peek.get_line(folder_path), f"folder  {folder_path.name}")
            self.assertEqual(peek.get_line(path), line)
