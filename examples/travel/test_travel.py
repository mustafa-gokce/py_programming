import unittest

import travel

# the tests have their own small dictionary, so new words in the program do not change them
WORDS = {"good": "bon", "morning": "matin"}


class TestTravel(unittest.TestCase):
    def test_known_word(self) -> None:
        self.assertEqual(travel.translate_word(word="good", words=WORDS), "bon")

    def test_unknown_word(self) -> None:
        self.assertEqual(travel.translate_word(word="train", words=WORDS), "[train]")

    def test_sentence(self) -> None:
        self.assertEqual(travel.translate(text="Good  morning", words=WORDS), "bon matin")
