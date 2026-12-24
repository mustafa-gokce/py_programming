import pathlib
import tempfile
import unittest

import store


class TestStore(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_folder = tempfile.TemporaryDirectory()
        self.path = pathlib.Path(self.temporary_folder.name) / "votes.json"

    def tearDown(self) -> None:
        self.temporary_folder.cleanup()

    def test_new_poll_has_no_votes(self) -> None:
        self.assertEqual(store.Poll(self.path).votes, {"Monday": 0, "Wednesday": 0, "Friday": 0})

    def test_add_vote_saves_the_votes(self) -> None:
        poll = store.Poll(self.path)
        poll.add_vote("Friday")
        poll.add_vote("Friday")
        self.assertEqual(store.Poll(self.path).votes, {"Monday": 0, "Wednesday": 0, "Friday": 2})

    def test_add_vote_ignores_an_unknown_day(self) -> None:
        poll = store.Poll(self.path)
        poll.add_vote("Sunday")
        self.assertEqual(poll.votes, {"Monday": 0, "Wednesday": 0, "Friday": 0})
