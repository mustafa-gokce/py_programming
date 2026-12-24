"""
Test the results of the games.
"""

import pathlib
import tempfile
import unittest

import results


class TestResults(unittest.TestCase):
    def test_missing_file_means_no_games(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "results.json"
            self.assertEqual(results.load_results(path), [])

    def test_saved_results_can_be_loaded(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "results.json"
            results.save_results(path=path, all_results=[4, 0])
            self.assertEqual(results.load_results(path), [4, 0])
