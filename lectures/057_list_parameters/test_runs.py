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
        self.assertEqual(runs.get_range([]), (0.0, 0.0))

    def test_fastest_runs_come_first_in_a_new_list(self) -> None:
        times = [15.2, 14.6, 14.9, 14.1]
        self.assertEqual(runs.get_fastest(times=times, count=3), [14.1, 14.6, 14.9])
        self.assertEqual(times, [15.2, 14.6, 14.9, 14.1])

    def test_runs_of_zero_seconds_are_left_out(self) -> None:
        times = [15.2, 0.0, 0.0, 14.1]
        self.assertEqual(runs.get_valid(times), [15.2, 14.1])

    def test_range_goes_from_shortest_to_longest(self) -> None:
        times = [14.9, 14.1, 15.2, 14.6]
        self.assertEqual(runs.get_range(times), (14.1, 15.2))
