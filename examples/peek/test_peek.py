import pathlib
import unittest

import peek


class TestPeek(unittest.TestCase):
    def test_get_extensions_counts_files_and_no_folders(self) -> None:
        extensions = peek.get_extensions(pathlib.Path("holiday"))
        self.assertEqual(extensions, {".jpg": 3, ".txt": 2})
