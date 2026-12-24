"""
Turn one row of the meter file into a reading with a day and a value.
"""

import dataclasses
import datetime


@dataclasses.dataclass(frozen=True)
class Reading:
    """
    One reading of the meter.
    """

    day: datetime.date  # day on which the meter was read
    value: int  # number on the meter, in kilowatt hours


def parse_row(row: list[str]) -> Reading:
    """
    Parse a row into a reading, a wrong row raises a ValueError.
    """
    # row must have two values, 2027-04-30,1,935 has three
    if len(row) != 2:
        raise ValueError("a row needs a day and a value")

    # convert both texts, a wrong one raises a ValueError
    day = datetime.date.fromisoformat(row[0])
    value = int(row[1])

    # expose the reading
    return Reading(day=day, value=value)
