"""
The values of the shopping list that somebody may want to change.
"""

import pathlib

HOST = "127.0.0.1"  # only programs on this computer can reach this address
PORT = 8000  # stands behind the host in the address
LIST_PATH = pathlib.Path("shopping.json")  # keeps the list when the server stops
PAGE_TITLE = "Shopping list"  # title of the page and its heading
