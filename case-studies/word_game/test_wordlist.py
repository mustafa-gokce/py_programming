"""
Test the words of the game.
"""

import unittest

import wordlist

LENGTH_MESSAGE = "Please type 5 letters."  # answer to a guess of another length


class TestWordlist(unittest.TestCase):
    def test_valid_guess_has_no_problem(self) -> None:
        self.assertEqual(wordlist.get_problem(guess="melon", length=5), "")

    def test_wrong_length_is_refused(self) -> None:
        self.assertEqual(wordlist.get_problem(guess="mel", length=5), LENGTH_MESSAGE)
        self.assertEqual(wordlist.get_problem(guess="lemons", length=5), LENGTH_MESSAGE)

    def test_other_characters_are_refused(self) -> None:
        problem = wordlist.get_problem(guess="mel0n", length=5)
        self.assertEqual(problem, wordlist.LETTERS_MESSAGE)
