import unittest

import wordlist


class TestWordlist(unittest.TestCase):
    def test_valid(self) -> None:
        self.assertEqual(wordlist.get_problem(guess="melon", length=5), "")

    def test_wrong_length(self) -> None:
        self.assertEqual(wordlist.get_problem(guess="mel", length=5), "Please type 5 letters.")
        self.assertEqual(wordlist.get_problem(guess="lemons", length=5), "Please type 5 letters.")

    def test_not_letters(self) -> None:
        self.assertEqual(wordlist.get_problem(guess="mel0n", length=5), "Please use letters only.")

    def test_chosen_word(self) -> None:
        word = wordlist.choose_word()
        self.assertIn(word, wordlist.WORDS)
