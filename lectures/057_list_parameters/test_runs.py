"""
Test the calculations with the times of some runs.
"""

import unittest

import runs


class TestRuns(unittest.TestCase):
    def test_average_counts_every_run(self) -> None:
        self.assertEqual(runs.get_average([15.0, 14.0, 13.0]), 14.0)

    def test_best_time_is_the_shortest(self) -> None:
        self.assertEqual(runs.get_best([15.0, 13.0, 14.0]), 13.0)

    def test_no_runs_give_zero(self) -> None:
        self.assertEqual(runs.get_average([]), 0.0)
        self.assertEqual(runs.get_best([]), 0.0)
