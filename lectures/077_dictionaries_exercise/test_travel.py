"""
Test the translation of single words and of a sentence.
"""

import unittest

import travel

WORDS = {"good": "bon", "morning": "matin"}  # own words, the program may get new ones


class TestTravel(unittest.TestCase):
    def test_known_word_is_translated(self) -> None:
        self.assertEqual(travel.translate_word(word="good", words=WORDS), "bon")

    def test_unknown_word_stands_in_brackets(self) -> None:
        self.assertEqual(travel.translate_word(word="train", words=WORDS), "[train]")

    def test_sentence_is_translated_word_by_word(self) -> None:
        translation = travel.translate(sentence="Good  morning", words=WORDS)
        self.assertEqual(translation, "bon matin")
