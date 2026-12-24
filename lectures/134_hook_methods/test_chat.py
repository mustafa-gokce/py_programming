"""
Test the answers of the chats without typing a line.
"""

import unittest

import chat


class TestChat(unittest.TestCase):
    """
    Chat test fixture.
    """

    def test_echo_repeats_the_line(self) -> None:
        echo = chat.EchoChat()
        self.assertEqual(echo.answer("hello"), "Echo: hello")

    def test_help_names_the_keys(self) -> None:
        helper = chat.HelpChat()
        self.assertEqual(helper.answer("save"), chat.HELP_TEXTS["save"])

    def test_unknown_topic_lists_all_topics(self) -> None:
        helper = chat.HelpChat()
        self.assertEqual(helper.answer("hello"), chat.TOPICS_ANSWER)
