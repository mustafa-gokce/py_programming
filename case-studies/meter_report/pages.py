"""
Turn the monthly consumption of a meter into the text and the page of a report.
"""

import html

UNITS_PER_MARK = 10  # kilowatt hours for one # of a bar
REPORT_TITLE = "Meter report"  # heading of the page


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


def get_html(title: str, totals: dict[str, int]) -> str:
    """
    Get an HTML page with the title as its heading and a table with a row for each month.
    """
    # create the rows, the page takes them as one text
    rows = [
        f"        <tr><td>{month}</td><td>{units}</td></tr>"
        for month, units in totals.items()
    ]
    table_rows = "\n".join(rows)

    # escape the title, the browser would read <draft> as a tag
    safe_title = html.escape(title)

    # expose the page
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
