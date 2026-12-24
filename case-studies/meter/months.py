"""
Calculate the electricity used in each month, from the readings of a meter.
"""

import readings


def get_months(all_readings: list[readings.Reading]) -> dict[str, int]:
    """
    Get the consumption of each month from readings that stand in the order of their days.
    The units between two readings count for the month of the later one.
    """
    if not all_readings:
        return {}

    # a consumption needs two readings, so the loop starts at the second one
    totals: dict[str, int] = {}
    previous = all_readings[0]
    for reading in all_readings[1:]:
        used = reading.value - previous.value
        month = f"{reading.day:%Y-%m}"
        totals[month] = totals.get(month, 0) + used
        previous = reading
    return totals
