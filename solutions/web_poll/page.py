"""
Build the HTML page of the poll.
"""

import settings

PAGE_ROUTE = "/"  # request for the page
VOTE_ROUTE = "/vote"  # request that adds a vote
DAY_KEY = "day"  # field of a form that holds the day


def _get_row(day: str, count: int) -> str:
    """
    Get the form of one day: its button, then the bar and the number of votes.
    """
    bar = "#" * count

    # expose the form, the hidden field is not shown but sent with the button
    return f"""    <form method="post" action="{VOTE_ROUTE}">
        <input type="hidden" name="{DAY_KEY}" value="{day}">
        <button>{day}</button> {bar} {count}
    </form>"""


def get_page(votes: dict[str, int]) -> str:
    """
    Get the page with the question and one form for each day.
    """
    rows = [_get_row(day=day, count=count) for day, count in votes.items()]
    poll_rows = "\n".join(rows)

    # expose the page
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Poll</title>
</head>
<body>
    <h1>{settings.QUESTION}</h1>
{poll_rows}
</body>
</html>
"""
