"""
The values of the poll that somebody may want to change.
"""

import pathlib

HOST = "127.0.0.1"  # only programs on this computer can reach this address
PORT = 8000  # stands behind the host in the address
VOTES_PATH = pathlib.Path("votes.json")  # keeps the votes when the server stops
DAYS = ("Monday", "Wednesday", "Friday")  # one button for each day, in this order
QUESTION = "Which day suits you for the meeting?"  # heading of the page
