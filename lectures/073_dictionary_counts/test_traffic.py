"""
Test the counts of the vehicles.
"""

import unittest

import traffic


class TestTraffic(unittest.TestCase):
    def test_repeated_vehicle_is_counted_again(self) -> None:
        self.assertEqual(traffic.get_counts(("car", "bus", "car")), {"car": 2, "bus": 1})

    def test_empty_road_has_no_counts(self) -> None:
        self.assertEqual(traffic.get_counts(()), {})
