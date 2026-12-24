"""
Test the rules of the colour code game.
"""

import random
import unittest

import pegs
import settings

SECRET = ("red", "green", "blue", "yellow")  # code in the tests of the score
LENGTH_MESSAGE = "Please type 4 colours."  # answer to a guess of another length
COLOUR_MESSAGE = "Unknown colour: pink"  # answer to a guess with pink
SEED = 1  # the same code in every run


class TestPegs(unittest.TestCase):
    def test_chosen_code_has_known_colours(self) -> None:
        # choose a code, it must have four colours
        random.seed(SEED)
        code = pegs.choose_code()
        self.assertEqual(len(code), 4)

        # every colour must be known
        for colour in code:
            with self.subTest(colour=colour):
                self.assertIn(colour, settings.COLOURS)

    def test_valid_guess_has_no_problem(self) -> None:
        self.assertEqual(pegs.get_problem(["red", "green", "blue", "red"]), "")

    def test_wrong_length_is_refused(self) -> None:
        problem = pegs.get_problem(["red", "green", "blue"])
        self.assertEqual(problem, LENGTH_MESSAGE)

    def test_unknown_colour_is_refused(self) -> None:
        problem = pegs.get_problem(["red", "green", "pink", "red"])
        self.assertEqual(problem, COLOUR_MESSAGE)

    def test_same_colours_are_all_right(self) -> None:
        score = pegs.get_score(secret=list(SECRET), guess=list(SECRET))
        self.assertEqual(score, (4, 0))

    def test_other_colours_score_nothing(self) -> None:
        secret = ["red", "green", "red", "green"]
        guess = ["blue", "white", "black", "blue"]
        self.assertEqual(pegs.get_score(secret=secret, guess=guess), (0, 0))

    def test_other_positions_are_counted(self) -> None:
        guess = ["green", "red", "blue", "white"]
        self.assertEqual(pegs.get_score(secret=list(SECRET), guess=guess), (1, 2))

    def test_colour_is_used_only_once(self) -> None:
        # only the green in the second position must count
        guess = ["green", "green", "white", "green"]
        self.assertEqual(pegs.get_score(secret=list(SECRET), guess=guess), (1, 0))

        # only one red must count, the code has no second one
        another_guess = ["white", "red", "red", "white"]
        score = pegs.get_score(secret=list(SECRET), guess=another_guess)
        self.assertEqual(score, (0, 1))
