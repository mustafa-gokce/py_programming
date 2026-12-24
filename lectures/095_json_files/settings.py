"""
Keep the settings of a user in the file data/settings.json.
"""

import json
import pathlib

DATA_FOLDER = pathlib.Path("data")  # holds every file that the program writes
SETTINGS_FILE = DATA_FOLDER / "settings.json"  # the values for the next run
NOTE_FILE = DATA_FOLDER / "about.txt"  # says what the folder is for
NOTE_TEXT = "The settings of the program are in this folder.\n"  # content of the note
FIRST_SETTINGS = {"name": "guest", "colour": "blue", "font_size": 12}  # for the first run


def load_settings(path: pathlib.Path) -> dict[str, str | int]:
    """
    Load the settings from the file.
    """
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def save_settings(path: pathlib.Path, values: dict[str, str | int]) -> None:
    """
    Save the settings in the file, and create its folder when it is missing.
    """
    path.parent.mkdir(exist_ok=True)

    # write the settings, the folder is there
    with open(path, "w", encoding="utf-8") as file:
        json.dump(values, file)


def main() -> None:
    """
    Show the settings and save them, with first values when there is no file yet.
    """
    # load the settings, in the first run the file is missing
    try:
        values = load_settings(SETTINGS_FILE)
    except FileNotFoundError:
        values = FIRST_SETTINGS

    # iterate over the settings, items gives key and value
    for key, value in values.items():
        print(f"{key}: {value}")

    # save the settings for the next run
    save_settings(path=SETTINGS_FILE, values=values)

    # note must exist, it says what the folder is for
    if not NOTE_FILE.exists():
        NOTE_FILE.write_text(NOTE_TEXT, encoding="utf-8")

    # show the note, it brings its own line end
    print(NOTE_FILE.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
