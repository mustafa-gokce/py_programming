"""
Test the type and the month of a file, and the plan of a folder.
"""

import datetime
import os
import pathlib
import tempfile
import unittest

import plan


class TestPlan(unittest.TestCase):
    """
    Move plan test fixture.
    """

    def test_get_kind_finds_a_known_extension(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("invoice.pdf")), "documents")

    def test_get_kind_ignores_capital_letters(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("harbour.JPG")), "pictures")

    def test_get_kind_gives_other_for_an_unknown_extension(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("backup.zip")), "other")

    def test_get_month_reads_the_time_of_the_file(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a file
            path = pathlib.Path(directory) / "notes.txt"
            path.write_text("call the bank\n", encoding="utf-8")

            # set its last change to May 2026
            seconds = datetime.datetime(year=2026, month=5, day=15, hour=12).timestamp()
            os.utime(path, (seconds, seconds))

            # expect the year and the month
            self.assertEqual(plan.get_month(path), "2026-05")

    def test_create_plan_lists_each_file_but_no_folder(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a file whose last change was in May 2026
            folder = pathlib.Path(directory)
            source = folder / "notes.txt"
            source.write_text("call the bank\n", encoding="utf-8")
            seconds = datetime.datetime(year=2026, month=5, day=15, hour=12).timestamp()
            os.utime(source, (seconds, seconds))

            # create a folder beside it
            (folder / "old").mkdir()

            # expect one move, for the file
            target = folder / "documents" / "2026-05" / "notes.txt"
            moves = plan.create_plan(folder)
            self.assertEqual(moves, [plan.Move(source=source, target=target)])

    def test_create_plan_leaves_every_file_at_its_place(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a file
            folder = pathlib.Path(directory)
            path = folder / "song.mp3"
            path.write_text("recording of a song\n", encoding="utf-8")

            # plan its move, the list itself is not needed here
            _ = plan.create_plan(folder)

            # the file must still be there, and nothing else
            self.assertEqual(list(folder.iterdir()), [path])

    def test_create_plan_leaves_out_the_log(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            folder = pathlib.Path(directory)
            (folder / plan.LOG_NAME).write_text("[]", encoding="utf-8")
            self.assertEqual(plan.create_plan(folder), [])
