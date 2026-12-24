import unittest

import rota


class TestRota(unittest.TestCase):
    """
    Keep what the duty plan does today.
    """

    def test_names_are_sorted(self) -> None:
        self.assertEqual(rota.load(), ["Lea", "Mia", "Nia", "Sam", "Tom"])

    def test_turns_start_again(self) -> None:
        turns = rota.turns(["Mia", "Tom"])
        self.assertEqual(next(turns), "Mia")
        self.assertEqual(next(turns), "Tom")
        self.assertEqual(next(turns), "Mia")

    def test_first_week(self) -> None:
        turns = rota.turns(rota.load())
        lines = rota.week(n=1, q=turns).split("\n")
        expected = [
            "week 1",
            "  Sat: Lea cooks, Mia shops",
            "  Sun: Nia cooks, Sam shops",
            "  Mon: Tom cooks, Lea shops",
        ]
        self.assertEqual(lines, expected)
