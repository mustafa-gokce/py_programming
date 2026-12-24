import unittest

import chat


class TestChat(unittest.TestCase):
    def test_echo(self) -> None:
        echo = chat.EchoChat()
        self.assertEqual(echo.answer("hello"), "Echo: hello")

    def test_help(self) -> None:
        helper = chat.HelpChat()
        self.assertEqual(helper.answer("save"), "Press Ctrl+S.")

    def test_unknown_topic(self) -> None:
        helper = chat.HelpChat()
        self.assertEqual(helper.answer("hello"), "Topics: save, copy, undo")
