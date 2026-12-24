"""
Read a packing list for a journey from a file and show it.
"""

PACKING_FILE = "packing.txt"  # one thing on each line, behind its count


def read_lines(name: str) -> list[str]:
    """
    Read the lines of a file into a list and leave out the empty ones.
    """
    lines: list[str] = []

    # iterate over the lines, without a mode open only reads
    with open(name, encoding="utf-8") as file:
        for line in file:
            # remove the "\n" of the line, an empty text is left out
            text = line.strip()
            if not text:
                continue

            # add the text to the list
            lines.append(text)

    # expose the lines, the file is closed
    return lines


def main() -> None:
    """
    Print the packing list from the file packing.txt, or say that it is missing.
    """
    # file must exist, only the call that can fail stands in try
    try:
        lines = read_lines(PACKING_FILE)
    except FileNotFoundError:
        # warn the user, there is no list to show
        warning_message = f"The file {PACKING_FILE} is missing."
        print(warning_message)
        return

    # show the list
    for text in lines:
        print(text)


if __name__ == "__main__":
    main()
