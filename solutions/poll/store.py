"""
Keep the votes of the poll, and save them in a file after each vote.
"""

import json
import pathlib


class Poll:
    """
    Hold the number of votes for each day, and the path of their file.
    """

    def __init__(self, path: pathlib.Path) -> None:
        self.path = path
        self.votes = {"Monday": 0, "Wednesday": 0, "Friday": 0}

        # before the first vote there is no file
        if path.exists():
            with open(path, encoding="utf-8") as file:
                self.votes = json.load(file)

    def add_vote(self, day: str) -> None:
        """
        Add one vote for a day of the poll, and save the votes.
        """
        # a request can name a day that the poll does not have
        if day not in self.votes:
            return

        # the file is written at once, so no vote is lost when the server stops
        self.votes[day] += 1
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(self.votes, file)
