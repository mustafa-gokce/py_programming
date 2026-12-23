import unittest

import runs


class TestRuns(unittest.TestCase):
    def test_average(self) -> None:
        self.assertEqual(runs.get_average([15.0, 14.0, 13.0]), 14.0)

    def test_no_runs(self) -> None:
        self.assertEqual(runs.get_average([]), 0.0)
        self.assertEqual(runs.get_best([]), 0.0)
