"""
Test the endless names with a team of two.
"""

import unittest

import turns


class TestTurns(unittest.TestCase):
    """
    Endless names test fixture.
    """

    def test_first_name_comes_again_after_the_last(self) -> None:
        names = turns.repeat_names(("Ada", "Ben"))
        self.assertEqual(next(names), "Ada")
        self.assertEqual(next(names), "Ben")
        self.assertEqual(next(names), "Ada")
