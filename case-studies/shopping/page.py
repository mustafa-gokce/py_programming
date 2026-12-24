"""
Build the HTML page of the shopping list.
"""

import html


def get_page(items: list[str]) -> str:
    """
    Get the page with a heading and one line for each item.
    """
    # escape turns < into &lt;, so the browser shows an item such as <b> as text
    rows = [f"        <li>{html.escape(item)}</li>" for item in items]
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
