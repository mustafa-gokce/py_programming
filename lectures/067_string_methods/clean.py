"""
Clean a name that somebody typed, before it is stored.
"""


def clean_name(text: str) -> str:
    """
    Clean a name: small letters, no spaces at the ends and one space in the place of two.
    """
    # keep each new string, a string itself cannot be changed
    name = text.strip()
    name = name.lower()

    # expose the name with one space in the place of two
    return name.replace("  ", " ")


def main() -> None:
    """
    Ask for a name, then print it cleaned and in capitals.
    """
    text = input("Name: ")
    name = clean_name(text)

    # show both forms, small letters to store it and capitals for a name badge
    print(f"Stored: {name}")
    print(f"Badge: {name.upper()}")


if __name__ == "__main__":
    main()
