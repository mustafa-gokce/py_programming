import unittest

import pegs


class TestPegs(unittest.TestCase):
    def test_chosen_code(self) -> None:
        code = pegs.choose_code()
        self.assertEqual(len(code), 4)
        for colour in code:
            self.assertIn(colour, pegs.COLOURS)

    def test_valid(self) -> None:
        self.assertEqual(pegs.get_problem(["red", "green", "blue", "red"]), "")

    def test_wrong_length(self) -> None:
        self.assertEqual(pegs.get_problem(["red", "green", "blue"]), "Please type 4 colours.")

    def test_unknown_colour(self) -> None:
        self.assertEqual(pegs.get_problem(["red", "green", "pink", "red"]), "Unknown colour: pink")

    def test_all_right(self) -> None:
        secret = ["red", "green", "blue", "yellow"]
        self.assertEqual(pegs.get_score(secret=secret, guess=["red", "green", "blue", "yellow"]), (4, 0))

    def test_none_right(self) -> None:
        secret = ["red", "green", "red", "green"]
        self.assertEqual(pegs.get_score(secret=secret, guess=["blue", "white", "black", "blue"]), (0, 0))

    def test_other_positions(self) -> None:
        secret = ["red", "green", "blue", "yellow"]
        self.assertEqual(pegs.get_score(secret=secret, guess=["green", "red", "blue", "white"]), (1, 2))

    def test_colour_used_once(self) -> None:
        secret = ["red", "green", "blue", "yellow"]
        self.assertEqual(pegs.get_score(secret=secret, guess=["green", "green", "white", "green"]), (1, 0))
        self.assertEqual(pegs.get_score(secret=secret, guess=["white", "red", "red", "white"]), (0, 1))
