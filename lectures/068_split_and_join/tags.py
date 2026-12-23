"""
Tidy a line of tags: separate the words, clean them and join them to one line again.
"""

TEXT = "red, big ,old"  # tags as somebody typed them, with uneven spaces


def split_tags(text: str) -> list[str]:
    """
    Split a line with commas into its clean tags, empty ones are left out.
    """
    words: list[str] = []
    for part in text.split(","):
        word = part.strip()

        # word must not be empty, two commas in a row leave an empty part
        if word:
            words.append(word)

    # expose the words
    return words


def join_tags(words: list[str]) -> str:
    """
    Join the tags to one line, with a comma and a space between two of them.
    """
    return ", ".join(words)


def main() -> None:
    """
    Print the parts of a line of tags, the clean tags and the new line.
    """
    # show the parts, split keeps the spaces around the commas
    print(TEXT.split(","))

    # show the clean tags, first as a list and then as one string
    words = split_tags(TEXT)
    print(words)
    print(join_tags(words))


if __name__ == "__main__":
    main()
