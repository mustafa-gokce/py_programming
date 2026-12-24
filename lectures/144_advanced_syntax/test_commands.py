"""
Test that both forms give the same answer to every command.
"""

import unittest

import commands

# line of the user and its answer, a command with a missing word is unknown
ANSWERS = (
    ("add milk", "add milk to the list"),
    ("remove milk", "remove milk from the list"),
    ("help", commands.HELP_ANSWER),
    ("add", commands.UNKNOWN_ANSWER),
    ("", commands.UNKNOWN_ANSWER),
)


class TestCommands(unittest.TestCase):
    """
    Shopping command test fixture.
    """

    def test_both_forms_give_the_same_answer(self) -> None:
        for line, answer in ANSWERS:
            with self.subTest(line=line):
                words = line.split()
                self.assertEqual(commands.get_answer_with_match(words), answer)
                self.assertEqual(commands.get_answer_with_if(words), answer)
