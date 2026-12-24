import pathlib
import tempfile
import unittest

import results


class TestResults(unittest.TestCase):
    def test_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "results.json"
            self.assertEqual(results.load_results(path), [])

    def test_save_and_load(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "results.json"
            results.save_results(path=path, all_results=[4, 0])
            self.assertEqual(results.load_results(path), [4, 0])
