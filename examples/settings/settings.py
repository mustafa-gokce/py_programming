"""
Keep the settings of a user in the file data/settings.json.
"""

import json
import pathlib

DATA_FOLDER = pathlib.Path("data")
SETTINGS_FILE = DATA_FOLDER / "settings.json"
NOTE_FILE = DATA_FOLDER / "about.txt"


def load_settings(path: pathlib.Path) -> dict[str, str | int]:
    """
    Get the settings from the file.
    """
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def save_settings(path: pathlib.Path, values: dict[str, str | int]) -> None:
    """
    Write the settings into the file, and make its folder when it is missing.
    """
    path.parent.mkdir(exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(values, file)


def main() -> None:
    """
    Show the settings and save them, with first values when there is no file yet.
    """
    # in the first run the file is missing
    try:
        values = load_settings(SETTINGS_FILE)
    except FileNotFoundError:
        values = {"name": "guest", "colour": "blue", "font_size": 12}

    # items gives each key with its value
    for key, value in values.items():
        print(f"{key}: {value}")
    save_settings(path=SETTINGS_FILE, values=values)

    # a note beside the settings says what the folder is for
    if not NOTE_FILE.exists():
        NOTE_FILE.write_text("The settings of the program are in this folder.\n", encoding="utf-8")
    print(NOTE_FILE.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
