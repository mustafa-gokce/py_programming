"""
Test the rules for a password one by one, and with special inputs.
"""

import unittest

import rules

LENGTH_REASON = "Use at least 10 characters."  # for a password that is too short


class TestRules(unittest.TestCase):
    def test_password_needs_ten_characters(self) -> None:
        self.assertEqual(rules.get_reasons("Garden-26"), [LENGTH_REASON])
        self.assertEqual(rules.get_reasons("Garden-202"), [])

    def test_password_needs_a_digit(self) -> None:
        self.assertEqual(rules.get_reasons("Summer-Garden"), [rules.DIGIT_REASON])

    def test_password_needs_a_capital_letter(self) -> None:
        self.assertEqual(rules.get_reasons("summer-2026"), [rules.CAPITAL_REASON])

    def test_empty_string_breaks_every_rule(self) -> None:
        reasons = [LENGTH_REASON, rules.DIGIT_REASON, rules.CAPITAL_REASON]
        self.assertEqual(rules.get_reasons(""), reasons)

    def test_ten_spaces_break_two_rules(self) -> None:
        reasons = [rules.DIGIT_REASON, rules.CAPITAL_REASON]
        self.assertEqual(rules.get_reasons("          "), reasons)
