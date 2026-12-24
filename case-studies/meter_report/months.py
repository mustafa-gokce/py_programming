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

    # iterate from the second reading on, a consumption needs two
    totals: dict[str, int] = {}
    previous_reading = all_readings[0]
    for reading in all_readings[1:]:
        used_units = reading.value - previous_reading.value
        month = f"{reading.day:%Y-%m}"
        totals[month] = totals.get(month, 0) + used_units
        previous_reading = reading

    # expose the months
    return totals
