"""
Keep the settings of a user in the file settings.json.
"""

import json

SETTINGS_FILE = "settings.json"  # in the folder in which the program is started
FIRST_SETTINGS = {"name": "guest", "colour": "blue", "font_size": 12}  # for the first run


def load_settings() -> dict[str, str | int]:
    """
    Load the settings from the file.
    """
    with open(SETTINGS_FILE, encoding="utf-8") as file:
        return json.load(file)


def save_settings(values: dict[str, str | int]) -> None:
    """
    Save the settings in the file.
    """
    with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
        json.dump(values, file)


def main() -> None:
    """
    Show the settings and save them, with first values when there is no file yet.
    """
    # load the settings, in the first run the file is missing
    try:
        values = load_settings()
    except FileNotFoundError:
        values = FIRST_SETTINGS

    # iterate over the settings, items gives key and value
    for key, value in values.items():
        print(f"{key}: {value}")

    # save the settings for the next run
    save_settings(values)


if __name__ == "__main__":
    main()
