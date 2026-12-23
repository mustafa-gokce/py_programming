"""
Tidy a line of tags that somebody typed: separate the words, clean them and join them to one line again.
"""


def split_tags(text: str) -> list[str]:
    """
    Get the tags of a line with commas, without spaces at their ends and without empty ones.
    """
    words: list[str] = []
    for part in text.split(","):
        word = part.strip()

        # a comma at the end or two commas in a row leave an empty part
        if word != "":
            words.append(word)
    return words


def join_tags(words: list[str]) -> str:
    """
    Get one line with the tags, with a comma and a space between two of them.
    """
    return ", ".join(words)


def main() -> None:
    """
    Print the parts of a line of tags, the clean tags and the new line.
    """
    text = "red, big ,old"

    # split keeps the spaces around the commas
    print(text.split(","))

    # the clean tags, first as a list and then as one string
    words = split_tags(text)
    print(words)
    print(join_tags(words))


if __name__ == "__main__":
    main()
