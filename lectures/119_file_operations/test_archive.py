"""
Test that a taken file name costs no file.
"""

import pathlib
import tempfile
import unittest

import archive


class TestArchive(unittest.TestCase):
    """
    Archive test fixture.
    """

    def test_move_file_keeps_the_file_that_is_there(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            # write a first report
            base = pathlib.Path(directory)
            folder = base / archive.ARCHIVE_FOLDER
            report = base / archive.REPORT_NAME
            report.write_text("first", encoding="utf-8")

            # the first report must move, its name is free
            first_moved = archive.move_file(source=report, folder=folder)
            self.assertTrue(expr=first_moved, msg="the name is free")

            # a second report with the same name must stay where it is
            report.write_text("second", encoding="utf-8")
            second_moved = archive.move_file(source=report, folder=folder)
            self.assertFalse(expr=second_moved, msg="the name is taken")

            # both texts must be there
            self.assertEqual(report.read_text(encoding="utf-8"), "second")
            archived_path = folder / archive.REPORT_NAME
            self.assertEqual(archived_path.read_text(encoding="utf-8"), "first")
