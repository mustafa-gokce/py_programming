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

    def test_new_kind_is_missing_in_the_old_ones(self) -> None:
        vehicles = ("car", "bike", "bike")
        old_vehicles = ("car", "truck")
        new_kinds = traffic.get_new_kinds(vehicles=vehicles, old_vehicles=old_vehicles)
        self.assertEqual(new_kinds, {"bike"})
