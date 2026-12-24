"""
Turn the monthly consumption of a meter into the text of a report.
"""

import html

UNITS_PER_MARK = 10


def get_text(totals: dict[str, int]) -> str:
    """
    Get a table with one line for each month, its units and a bar of #, and the total below.
    """
    lines = ["month    units"]
    total = 0
    for month, units in totals.items():
        total += units
        bar = "#" * (units // UNITS_PER_MARK)

        # :>5 puts the number at the right end of a column that is 5 wide
        lines.append(f"{month}  {units:>5}  {bar}")

    # the reader can compare the total with the meter
    lines.append(f"total    {total:>5}")
    return "\n".join(lines)


def get_html(title: str, totals: dict[str, int]) -> str:
    """
    Get an HTML page with the title as its heading and a table with one row for each month.
    """
    # the rows are made first, then inserted into the page as one string
    rows = [f"        <tr><td>{month}</td><td>{units}</td></tr>" for month, units in totals.items()]
    table_rows = "\n".join(rows)

    # without escape, the browser reads a word such as <draft> as a tag and does not show it
    safe_title = html.escape(title)
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>{safe_title}</title>
</head>
<body>
    <h1>{safe_title}</h1>
    <table>
        <tr><th>month</th><th>units</th></tr>
{table_rows}
    </table>
</body>
</html>
"""
