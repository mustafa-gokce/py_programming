"""
Test the words of the game.
"""

import random
import unittest

import settings
import wordlist

LENGTH_MESSAGE = "Please type 5 letters."  # answer to a guess of another length
SEED = 1  # the same choice in every run


class TestWordlist(unittest.TestCase):
    def test_valid_guess_has_no_problem(self) -> None:
        self.assertEqual(wordlist.get_problem(guess="melon", length=5), "")

    def test_wrong_length_is_refused(self) -> None:
        self.assertEqual(wordlist.get_problem(guess="mel", length=5), LENGTH_MESSAGE)
        self.assertEqual(wordlist.get_problem(guess="lemons", length=5), LENGTH_MESSAGE)

    def test_other_characters_are_refused(self) -> None:
        problem = wordlist.get_problem(guess="mel0n", length=5)
        self.assertEqual(problem, settings.LETTERS_MESSAGE)

    def test_chosen_word_is_in_the_list(self) -> None:
        random.seed(SEED)
        word = wordlist.choose_word()
        self.assertIn(word, settings.WORDS)
