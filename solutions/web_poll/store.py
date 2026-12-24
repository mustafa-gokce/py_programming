"""
Keep the votes of the poll, and save them in a file after each vote.
"""

import json
import pathlib

import settings


class Poll:
    """
    Poll about the day of a meeting, its votes are kept in a file.
    """

    def __init__(self, path: pathlib.Path) -> None:
        """
        Create a poll without votes, its method load reads the file.
        """
        self._path = path  # file of the votes
        self.votes: dict[str, int] = {}  # number of votes for each day

        # every day must have its number, also without a vote
        for day in settings.DAYS:
            self.votes[day] = 0

    def load(self) -> None:
        """
        Load the votes from the file, without a file they stay at zero.
        """
        # the file must exist, there is none before the first vote
        if not self._path.exists():
            return

        # read the votes of all days
        with open(self._path, encoding="utf-8") as file:
            self.votes = json.load(file)

    def add_vote(self, day: str) -> None:
        """
        Add one vote for a day of the poll, and save the votes.
        """
        # the day must be in the poll, a request can name another one
        if day not in self.votes:
            return

        # save each vote at once, so that none is lost when the server stops
        self.votes[day] += 1
        with open(self._path, "w", encoding="utf-8") as file:
            json.dump(self.votes, file)
