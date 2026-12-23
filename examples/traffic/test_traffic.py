import unittest

import traffic


class TestTraffic(unittest.TestCase):
    def test_repeated_vehicle(self) -> None:
        self.assertEqual(traffic.get_counts(["car", "bus", "car"]), {"car": 2, "bus": 1})

    def test_empty_list(self) -> None:
        self.assertEqual(traffic.get_counts([]), {})

    def test_new_kinds(self) -> None:
        new_kinds = traffic.get_new_kinds(today=["car", "bike", "bike"], yesterday=["car", "truck"])
        self.assertEqual(new_kinds, {"bike"})
