"""
Clean a name that somebody typed, before it is stored.
"""


def clean_name(text: str) -> str:
    """
    Get the name in small letters, without spaces at the ends and with one space where two were typed.
    """
    # a string cannot be changed: strip returns a new one, which has to be stored
    name = text.strip()
    name = name.lower()
    return name.replace("  ", " ")


def main() -> None:
    """
    Ask for a name, then print it cleaned and in capitals.
    """
    text = input("Name: ")
    name = clean_name(text)

    # small letters to store it, capitals for a name badge
    print(f"Stored: {name}")
    print(f"Badge: {name.upper()}")


if __name__ == "__main__":
    main()
