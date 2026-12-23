"""
Tell whether notifications are off at an hour of the day.
"""

QUIET_START = 22
QUIET_END = 6  # the first hour that is not quiet any more


def is_quiet(hour: int) -> bool:
    """
    Tell whether notifications are off at this hour, from 0 to 23.
    """
    return hour >= QUIET_START or hour < QUIET_END
