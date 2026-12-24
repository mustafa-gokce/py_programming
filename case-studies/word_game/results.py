"""
Keep the result of each game in a file: the number of guesses, or 0 for a lost game.
"""

import json
import pathlib

import settings


def load_results(path: pathlib.Path) -> list[int]:
    """
    Load the results of the earlier games, or an empty list when there is no file yet.
    A damaged file raises a ValueError.
    """
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except ValueError:
        # the message must name the file, the one of json does not
        warning_message = f"the file {path} is damaged, repair or rename it"
        raise ValueError(warning_message)


def save_results(path: pathlib.Path, all_results: list[int]) -> None:
    """
    Save the results of all games in the file.
    """
    with open(path, "w", encoding="utf-8") as file:
        json.dump(all_results, file)


def get_summary(all_results: list[int]) -> str:
    """
    Get the number of games, and a bar for each number of guesses.
    A bar has one # for each game that was won with that number.
    """
    lines = [f"Games: {len(all_results)}, lost: {all_results.count(0)}"]
    for number in range(1, settings.MAXIMUM_GUESS_COUNT + 1):
        bar = "#" * all_results.count(number)
        lines.append(f"{number} |{bar}")

    # expose the lines as one string
    return "\n".join(lines)
