"""
Turn the monthly consumption of a meter into the text of a report.
"""

UNITS_PER_MARK = 10


def get_text(totals: dict[str, int]) -> str:
    """
    Get a table with one line for each month, its units and a bar of #, and the total below.
    """
    lines = ["month    units"]
    total = 0
    for month, units in totals.items():
        # :>5 puts the number at the right end of a column that is 5 wide
        bar = "#" * (units // UNITS_PER_MARK)
        lines.append(f"{month}  {units:>5}  {bar}")
        total += units

    # the reader can compare the total with the meter
    lines.append(f"total    {total:>5}")
    return "\n".join(lines)
