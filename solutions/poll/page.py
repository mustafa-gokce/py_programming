"""
Build the HTML page of the poll.
"""


def get_row(day: str, count: int) -> str:
    """
    Get the form of one day: its button, then the bar and the number of votes.
    """
    bar = "#" * count
    return f"""    <form method="post" action="/vote">
        <input type="hidden" name="day" value="{day}">
        <button>{day}</button> {bar} {count}
    </form>"""


def get_page(votes: dict[str, int]) -> str:
    """
    Get the page with the question and one form for each day.
    """
    rows = [get_row(day=day, count=count) for day, count in votes.items()]
    poll_rows = "\n".join(rows)
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Poll</title>
</head>
<body>
    <h1>Which day suits you for the meeting?</h1>
{poll_rows}
</body>
</html>
"""
