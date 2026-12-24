"""
Keep the result of each game in a file: the number of guesses, or 0 for a lost game.
"""

import json
import pathlib

RESULTS_FILE = pathlib.Path("results.json")
MAXIMUM_GUESSES = 6


def load_results(path: pathlib.Path) -> list[int]:
    """
    Get the results of the earlier games, or an empty list when there is no file yet.
    A damaged file raises a ValueError.
    """
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except ValueError:
        # the message of json does not name the file, so we raise our own
        raise ValueError(f"the file {path} is damaged, repair or rename it")


def save_results(path: pathlib.Path, all_results: list[int]) -> None:
    """
    Write the results of all games into the file.
    """
    with open(path, "w", encoding="utf-8") as file:
        json.dump(all_results, file)


def get_summary(all_results: list[int]) -> str:
    """
    Get the number of games, and a bar with one # for each game that was won with that number of guesses.
    """
    lines = [f"Games: {len(all_results)}, lost: {all_results.count(0)}"]
    for number in range(1, MAXIMUM_GUESSES + 1):
        bar = "#" * all_results.count(number)
        lines.append(f"{number} |{bar}")
    return "\n".join(lines)
