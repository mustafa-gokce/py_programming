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

    name: str  # what has to be done
    days: int  # days until it is due again
    last_done: datetime.date  # day on which it was last done

    def is_due(self, today: datetime.date) -> bool:
        """
        Get whether the chore is due on the day today.
        """
        return (today - self.last_done).days >= self.days
