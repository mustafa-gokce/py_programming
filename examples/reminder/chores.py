"""
Keep chores that come back after a number of days.
"""

import dataclasses
import datetime
import json
import pathlib


@dataclasses.dataclass
class Chore:
    """
    A chore that is due again some days after it was last done.
    """

    name: str
    days: int
    last_done: datetime.date

    def is_due(self, today: datetime.date) -> bool:
        """
        Tell whether the chore is due on the day today.
        """
        return (today - self.last_done).days >= self.days


def load_chores(path: pathlib.Path) -> list[Chore]:
    """
    Get the chores of the file, or an empty list when there is no file yet.
    """
    # before the first save there is no file
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as file:
        rows = json.load(file)

    # the file holds each date as a string, such as 2027-03-01
    all_chores: list[Chore] = []
    for row in rows:
        day = datetime.date.fromisoformat(row["last_done"])
        all_chores.append(Chore(name=row["name"], days=row["days"], last_done=day))
    return all_chores


def save_chores(path: pathlib.Path, all_chores: list[Chore]) -> None:
    """
    Write the chores into the file, each one as a dictionary.
    """
    # json has no type for dates, so each date is written as a string
    rows: list[dict[str, str | int]] = []
    for chore in all_chores:
        rows.append({"name": chore.name, "days": chore.days, "last_done": chore.last_done.isoformat()})
    with open(path, "w", encoding="utf-8") as file:
        json.dump(rows, file)
