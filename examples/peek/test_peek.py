import datetime
import os
import pathlib
import tempfile
import unittest

import peek


class TestPeek(unittest.TestCase):
    def test_get_extensions_counts_files_and_no_folders(self) -> None:
        extensions = peek.get_extensions(pathlib.Path("holiday"))
        self.assertEqual(extensions, {".jpg": 3, ".txt": 2})

    def test_get_facts_shows_month_and_size(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "list.txt"
            path.write_text("bread\n", encoding="utf-8", newline="")
            seconds = datetime.datetime(year=2026, month=3, day=15, hour=12).timestamp()
            os.utime(path, (seconds, seconds))
            self.assertEqual(peek.get_facts(path), "2026-03    6 bytes")
