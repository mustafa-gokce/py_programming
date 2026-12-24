"""
Keep the settings of a user in the file settings.json.
"""

import json

SETTINGS_FILE = "settings.json"


def load_settings() -> dict[str, str | int]:
    """
    Get the settings from the file.
    """
    with open(SETTINGS_FILE, encoding="utf-8") as file:
        return json.load(file)


def save_settings(values: dict[str, str | int]) -> None:
    """
    Write the settings into the file.
    """
    with open(SETTINGS_FILE, "w", encoding="utf-8") as file:
        json.dump(values, file)


def main() -> None:
    """
    Show the settings and save them, with first values when there is no file yet.
    """
    # in the first run the file is missing
    try:
        values = load_settings()
    except FileNotFoundError:
        values = {"name": "guest", "colour": "blue", "font_size": 12}

    # items gives each key with its value
    for key, value in values.items():
        print(f"{key}: {value}")
    save_settings(values)


if __name__ == "__main__":
    main()
