"""
Build the HTML page of the shopping list.
"""

import html

import settings

PAGE_ROUTE = "/"  # request for the page
ADD_ROUTE = "/add"  # request that adds an item
REMOVE_ROUTE = "/remove"  # request that removes an item
ITEM_KEY = "item"  # field of a form that holds the item


def get_row(item: str) -> str:
    """
    Get one line of the list: the item and the button that removes it.
    """
    # escape turns < into &lt; and " into &quot;, so an item such as <b> stays text
    name = html.escape(item)

    # expose the line, the hidden field is not shown but sent with the button
    return f"""        <li>
            <form method="post" action="{REMOVE_ROUTE}">
                {name}
                <input type="hidden" name="{ITEM_KEY}" value="{name}">
                <button>Remove</button>
            </form>
        </li>"""


def get_page(items: list[str]) -> str:
    """
    Get the page with a heading and one line for each item.
    """
    rows = [get_row(item) for item in items]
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
