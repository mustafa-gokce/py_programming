"""
Test the search in the messages of a service.
"""

import unittest

import messages


class TestMessages(unittest.TestCase):
    """
    Service messages test fixture.
    """

    def test_errors_lose_their_level(self) -> None:
        text = "INFO: service started\nERROR: disk full\nERROR: no answer\n"
        self.assertEqual(messages.get_errors(text), ["disk full", "no answer"])

    def test_word_inside_a_message_is_no_error(self) -> None:
        self.assertEqual(messages.get_errors("INFO: no ERROR: today"), [])

    def test_level_ends_before_the_colon(self) -> None:
        self.assertEqual(messages.get_level("WARNING: disk almost full"), "WARNING")

    def test_line_without_colon_has_no_level(self) -> None:
        self.assertEqual(messages.get_level("disk almost full"), "")
