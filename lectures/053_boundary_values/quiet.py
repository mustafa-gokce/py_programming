"""
Get whether notifications are off at an hour of the day.
"""

QUIET_START = 22  # the first quiet hour
QUIET_END = 6  # the first hour that is not quiet any more


def is_quiet(hour: int) -> bool:
    """
    Get whether notifications are off at this hour, from 0 to 23.
    """
    # expose the answer, the quiet hours go over midnight, so one side is enough
    return hour >= QUIET_START or hour < QUIET_END
