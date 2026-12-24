"""
Keep the result of each game in a file: the number of guesses, or 0 for a lost game.
"""

import json
import pathlib

RESULTS_FILE = pathlib.Path("results.json")


def load_results(path: pathlib.Path) -> list[int]:
    """
    Get the results of the earlier games, or an empty list when there is no file yet.
    """
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_results(path: pathlib.Path, all_results: list[int]) -> None:
    """
    Write the results of all games into the file.
    """
    with open(path, "w", encoding="utf-8") as file:
        json.dump(all_results, file)
