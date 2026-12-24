"""
Build the HTML page of the shopping list.
"""

import html


def get_row(item: str) -> str:
    """
    Get one line of the list: the item and the button that removes it.
    """
    # escape turns < into &lt; and " into &quot;, so an item such as <b> stays text
    name = html.escape(item)

    # the browser does not show the hidden field, but sends it when the button is clicked
    return f"""        <li>
            <form method="post" action="/remove">
                {name}
                <input type="hidden" name="item" value="{name}">
                <button>Remove</button>
            </form>
        </li>"""


def get_page(items: list[str]) -> str:
    """
    Get the page with a heading and one line for each item.
    """
    rows = [get_row(item) for item in items]
    list_rows = "\n".join(rows)
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Shopping list</title>
</head>
<body>
    <h1>Shopping list</h1>
    <ul>
{list_rows}
    </ul>
    <form method="post" action="/add">
        <input name="item">
        <button>Add</button>
    </form>
</body>
</html>
"""
