import unittest

import morse


class TestMorse(unittest.TestCase):
    def test_letters(self) -> None:
        self.assertEqual(morse.get_code("sos"), "... --- ...")

    def test_unknown_character(self) -> None:
        self.assertEqual(morse.get_code("s7"), "... ?")
