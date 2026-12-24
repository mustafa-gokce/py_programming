"""
Test the votes of the poll with a file in a temporary folder.
"""

import pathlib
import tempfile
import unittest

import store

NO_VOTES = {"Monday": 0, "Wednesday": 0, "Friday": 0}  # votes of a new poll


class TestStore(unittest.TestCase):
    """
    Poll test fixture.
    """

    def setUp(self) -> None:
        self.temporary_folder = tempfile.TemporaryDirectory()  # new for each test

        # file of the votes, there is none before the first vote
        self.path = pathlib.Path(self.temporary_folder.name) / "votes.json"

        # load the poll, its votes stay at zero without a file
        self.poll = store.Poll(self.path)  # without votes in each test
        self.poll.load()

    def tearDown(self) -> None:
        self.temporary_folder.cleanup()

    def test_new_poll_has_no_votes(self) -> None:
        self.assertEqual(self.poll.votes, NO_VOTES)

    def test_add_vote_saves_the_votes(self) -> None:
        # vote two times for the same day
        self.poll.add_vote("Friday")
        self.poll.add_vote("Friday")

        # a second poll must find both votes in the file
        saved_poll = store.Poll(self.path)
        saved_poll.load()
        self.assertEqual(saved_poll.votes, {"Monday": 0, "Wednesday": 0, "Friday": 2})

    def test_add_vote_ignores_an_unknown_day(self) -> None:
        self.poll.add_vote("Sunday")
        self.assertEqual(self.poll.votes, NO_VOTES)
