"""
Test what the duty plan does today.
"""

import unittest

import rota


class TestRota(unittest.TestCase):
    """
    Duty plan test fixture.
    """

    def test_names_are_sorted(self) -> None:
        self.assertEqual(rota.load(), ["Lea", "Mia", "Nia", "Sam", "Tom"])

    def test_turns_start_again(self) -> None:
        turns = rota.turns(["Mia", "Tom"])
        self.assertEqual(next(turns), "Mia")
        self.assertEqual(next(turns), "Tom")
        self.assertEqual(next(turns), "Mia")

    def test_first_week_has_two_names_a_day(self) -> None:
        # create the turns from the names of the program
        turns = rota.turns(rota.load())

        # plan the first week, its text becomes a list of lines
        lines = rota.week(n=1, q=turns).split("\n")

        # expect two names on each day, in the order of the names
        expected_lines = [
            "week 1",
            "  Sat: Lea cooks, Mia shops",
            "  Sun: Nia cooks, Sam shops",
            "  Mon: Tom cooks, Lea shops",
        ]
        self.assertEqual(lines, expected_lines)
