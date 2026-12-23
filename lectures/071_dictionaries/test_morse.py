"""
Test the Morse code with known letters and with an unknown character.
"""

import unittest

import morse


class TestMorse(unittest.TestCase):
    def test_known_letters_give_their_codes(self) -> None:
        self.assertEqual(morse.get_code("sos"), "... --- ...")

    def test_unknown_character_gives_a_question_mark(self) -> None:
        self.assertEqual(morse.get_code("s7"), "... ?")
