import datetime
import os
import pathlib
import tempfile
import unittest

import plan


class TestPlan(unittest.TestCase):
    def test_get_kind_finds_a_known_extension(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("invoice.pdf")), "documents")

    def test_get_kind_ignores_capital_letters(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("harbour.JPG")), "pictures")

    def test_get_kind_gives_other_for_an_unknown_extension(self) -> None:
        self.assertEqual(plan.get_kind(pathlib.Path("backup.zip")), "other")

    def test_get_month_reads_the_time_of_the_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "notes.txt"
            path.write_text("call the bank\n", encoding="utf-8")
            seconds = datetime.datetime(year=2026, month=5, day=15, hour=12).timestamp()
            os.utime(path, (seconds, seconds))
            self.assertEqual(plan.get_month(path), "2026-05")

    def test_make_plan_lists_each_file_but_no_folder(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            source = pathlib.Path(folder) / "notes.txt"
            source.write_text("call the bank\n", encoding="utf-8")
            seconds = datetime.datetime(year=2026, month=5, day=15, hour=12).timestamp()
            os.utime(source, (seconds, seconds))
            (pathlib.Path(folder) / "old").mkdir()
            target = pathlib.Path(folder) / "documents" / "2026-05" / "notes.txt"
            self.assertEqual(plan.make_plan(pathlib.Path(folder)), [plan.Move(source=source, target=target)])

    def test_make_plan_leaves_every_file_at_its_place(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "song.mp3"
            path.write_text("recording of a song\n", encoding="utf-8")
            plan.make_plan(pathlib.Path(folder))
            self.assertEqual(list(pathlib.Path(folder).iterdir()), [path])

    def test_make_plan_leaves_out_the_log(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            (pathlib.Path(folder) / plan.LOG_NAME).write_text("[]", encoding="utf-8")
            self.assertEqual(plan.make_plan(pathlib.Path(folder)), [])
