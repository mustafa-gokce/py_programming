import pathlib
import tempfile
import unittest

import results


class TestResults(unittest.TestCase):
    def test_missing_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "results.json"
            self.assertEqual(results.load_results(path), [])

    def test_damaged_file(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "results.json"
            path.write_text("[4, 0", encoding="utf-8")
            with self.assertRaises(ValueError) as caught:
                results.load_results(path)
            self.assertIn("results.json", str(caught.exception))

    def test_save_and_load(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "results.json"
            results.save_results(path=path, all_results=[4, 0])
            self.assertEqual(results.load_results(path), [4, 0])

    def test_summary(self) -> None:
        summary = results.get_summary([3, 0, 4, 3])
        self.assertEqual(summary, "Games: 4, lost: 1\n1 |\n2 |\n3 |##\n4 |#\n5 |\n6 |")
