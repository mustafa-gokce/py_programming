"""
Test the words of the game.
"""

import pathlib
import random
import tempfile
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
        self.assertIn(word, wordlist.load_words(settings.WORD_FILE))

    def test_bad_lines_are_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "words.txt"
            path.write_text("lemon\n\ncar\nlemons\n Melon \n", encoding="utf-8")
            self.assertEqual(wordlist.load_words(path), ["lemon", "melon"])

    def test_file_without_valid_word_is_refused(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "words.txt"
            path.write_text("car\n\nlemons\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                wordlist.load_words(path)
