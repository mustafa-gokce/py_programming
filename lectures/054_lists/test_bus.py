"""
Test the part of a bus line that comes after the first stop.
"""

import unittest

import bus


class TestBus(unittest.TestCase):
    def test_next_stops_end_before_the_fifth_stop(self) -> None:
        stops = ["Station", "Library", "Market", "School", "Hospital"]
        self.assertEqual(bus.get_next_stops(stops), ["Library", "Market", "School"])

    def test_short_line_gives_the_stops_that_it_has(self) -> None:
        self.assertEqual(bus.get_next_stops(["Station", "Library"]), ["Library"])
