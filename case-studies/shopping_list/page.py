"""
Build the HTML page of the shopping list.
"""

import html

import settings

PAGE_ROUTE = "/"  # request for the page
ADD_ROUTE = "/add"  # request that adds an item
ITEM_KEY = "item"  # field of a form that holds the item


def get_page(items: list[str]) -> str:
    """
    Get the page with a heading and one line for each item.
    """
    # create the lines, escape turns < into &lt; so that <b> is shown as text
    rows = [f"        <li>{html.escape(item)}</li>" for item in items]
    list_rows = "\n".join(rows)

    # expose the page
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>{settings.PAGE_TITLE}</title>
</head>
<body>
    <h1>{settings.PAGE_TITLE}</h1>
    <ul>
{list_rows}
    </ul>
    <form method="post" action="{ADD_ROUTE}">
        <input name="{ITEM_KEY}">
        <button>Add</button>
    </form>
</body>
</html>
"""
