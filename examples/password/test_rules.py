import unittest

import rules


class TestRules(unittest.TestCase):
    def test_length(self) -> None:
        self.assertEqual(rules.find_reasons("Garden-26"), ["Use at least 10 characters."])
        self.assertEqual(rules.find_reasons("Garden-202"), [])

    def test_digit(self) -> None:
        self.assertEqual(rules.find_reasons("Summer-Garden"), ["Add a digit."])

    def test_capital(self) -> None:
        self.assertEqual(rules.find_reasons("summer-2026"), ["Add a capital letter."])

    def test_empty_string(self) -> None:
        reasons = ["Use at least 10 characters.", "Add a digit.", "Add a capital letter."]
        self.assertEqual(rules.find_reasons(""), reasons)

    def test_spaces(self) -> None:
        self.assertEqual(rules.find_reasons("          "), ["Add a digit.", "Add a capital letter."])
