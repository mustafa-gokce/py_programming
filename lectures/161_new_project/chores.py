"""
Keep chores that come back after a number of days.
"""

import dataclasses
import datetime
import json
import pathlib

NAME_KEY = "name"  # field of a chore in the file
DAYS_KEY = "days"  # days until it is due again
LAST_DONE_KEY = "last_done"  # its date, as a string


@dataclasses.dataclass
class Chore:
    """
    A chore that is due again some days after it was last done.
    """

    name: str  # what has to be done
    days: int  # days until it is due again
    last_done: datetime.date  # day on which it was last done

    def is_due(self, today: datetime.date) -> bool:
        """
        Get whether the chore is due on the day today.
        """
        return (today - self.last_done).days >= self.days


def mark_done(all_chores: list[Chore], name: str, day: datetime.date) -> None:
    """
    Mark each chore with this name as done on a day.
    """
    for chore in all_chores:
        if chore.name == name:
            chore.last_done = day


def load_chores(path: pathlib.Path) -> list[Chore]:
    """
    Load the chores of the file, or an empty list when there is no file yet.
    """
    # the file must exist, before the first save there is none
    if not path.exists():
        return []

    # load the rows, each one is a dictionary
    with open(path, encoding="utf-8") as file:
        rows = json.load(file)

    # create a chore from each row, its date is a string such as 2027-03-01
    all_chores: list[Chore] = []
    for row in rows:
        day = datetime.date.fromisoformat(row[LAST_DONE_KEY])
        all_chores.append(Chore(name=row[NAME_KEY], days=row[DAYS_KEY], last_done=day))

    # expose the chores
    return all_chores


def save_chores(path: pathlib.Path, all_chores: list[Chore]) -> None:
    """
    Save the chores in the file, each one as a dictionary.
    """
    # create a row for each chore, its date becomes a string because json has no dates
    rows = [
        {
            NAME_KEY: chore.name,
            DAYS_KEY: chore.days,
            LAST_DONE_KEY: chore.last_done.isoformat(),
        }
        for chore in all_chores
    ]

    # replace the content of the file
    with open(path, "w", encoding="utf-8") as file:
        json.dump(rows, file)
