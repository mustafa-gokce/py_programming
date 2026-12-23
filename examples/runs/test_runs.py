import unittest

import runs


class TestRuns(unittest.TestCase):
    def test_average(self) -> None:
        self.assertEqual(runs.get_average([15.0, 14.0, 13.0]), 14.0)

    def test_no_runs(self) -> None:
        self.assertEqual(runs.get_average([]), 0.0)
        self.assertEqual(runs.get_best([]), 0.0)
        self.assertEqual(runs.get_range([]), (0.0, 0.0))

    def test_fastest(self) -> None:
        times = [15.2, 14.6, 14.9, 14.1]
        self.assertEqual(runs.get_fastest(times=times, count=3), [14.1, 14.6, 14.9])
        self.assertEqual(times, [15.2, 14.6, 14.9, 14.1])

    def test_valid(self) -> None:
        times = [15.2, 0.0, 0.0, 14.1]
        self.assertEqual(runs.get_valid(times), [15.2, 14.1])

    def test_range(self) -> None:
        times = [14.9, 14.1, 15.2, 14.6]
        self.assertEqual(runs.get_range(times), (14.1, 15.2))
