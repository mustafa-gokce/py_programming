"""
Turn one row of the meter file into a reading with a day and a value.
"""

import dataclasses
import datetime


@dataclasses.dataclass
class Reading:
    """
    One reading of the meter.
    """

    day: datetime.date
    value: int


def parse_row(row: list[str]) -> Reading:
    """
    Get the reading of a row, or raise a ValueError when the row is wrong.
    """
    # without this check, the row 2027-04-30,1,935 would give the value 1
    if len(row) != 2:
        raise ValueError("a row needs a day and a value")

    # both conversions raise a ValueError for a text they cannot read
    day = datetime.date.fromisoformat(row[0])
    return Reading(day=day, value=int(row[1]))
