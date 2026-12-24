import pathlib
import tempfile
import unittest

import archive


class TestArchive(unittest.TestCase):
    def test_move_file_keeps_the_file_that_is_there(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = pathlib.Path(directory)
            folder = base / "archive"
            report = base / "report.txt"
            report.write_text("first", encoding="utf-8")
            self.assertTrue(expr=archive.move_file(source=report, folder=folder), msg="the name is free")

            # a new report with the same name has to stay where it is
            report.write_text("second", encoding="utf-8")
            self.assertFalse(expr=archive.move_file(source=report, folder=folder), msg="the name is taken")
            self.assertEqual(report.read_text(encoding="utf-8"), "second")
            self.assertEqual((folder / "report.txt").read_text(encoding="utf-8"), "first")
