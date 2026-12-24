"""
Turn the monthly consumption of a meter into the text of a report.
"""

UNITS_PER_MARK = 10  # kilowatt hours for one # of a bar


def get_text(totals: dict[str, int]) -> str:
    """
    Get a table with one line for each month, its units and its bar, and the total below.
    """
    lines = ["month    units"]
    for month, units in totals.items():
        bar = "#" * (units // UNITS_PER_MARK)

        # add the line, :>5 moves the number to the right
        lines.append(f"{month}  {units:>5}  {bar}")

    # add the total, the reader can compare it with the meter
    total = sum(totals.values())
    lines.append(f"total    {total:>5}")

    # expose the table as one text
    return "\n".join(lines)
