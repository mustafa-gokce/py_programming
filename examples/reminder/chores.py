"""
Keep chores that come back after a number of days.
"""

import dataclasses
import datetime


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
