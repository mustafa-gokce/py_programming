"""
Put a number and the right word together, such as 1 file or 3 files.
"""


def get_text(count: int, one: str, many: str) -> str:
    """
    Get the number with the word for one or for many.
    """
    if count != 1:
        return f"{count} {many}"

    # expose the text with the word for one
    return f"{count} {one}"


def main() -> None:
    """
    Ask for a number of apples and show it with the word.
    """
    apple_count = int(input("Number of apples: "))
    print(get_text(count=apple_count, one="apple", many="apples"))


if __name__ == "__main__":
    main()
