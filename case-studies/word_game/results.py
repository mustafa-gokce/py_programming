"""
Keep the result of each game in a file: the number of guesses, or 0 for a lost game.
"""

import json
import pathlib


def load_results(path: pathlib.Path) -> list[int]:
    """
    Load the results of the earlier games, or an empty list when there is no file yet.
    """
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_results(path: pathlib.Path, all_results: list[int]) -> None:
    """
    Save the results of all games in the file.
    """
    with open(path, "w", encoding="utf-8") as file:
        json.dump(all_results, file)
