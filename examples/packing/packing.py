"""
Read a packing list for a journey from a file and show it.
"""


def read_lines(name: str) -> list[str]:
    """
    Read the lines of a file into a list and leave out the empty ones.
    """
    lines: list[str] = []

    # without a mode, open reads the file, and for takes one line at a time
    with open(name, encoding="utf-8") as file:
        for line in file:
            # strip removes the "\n" of the line, because print adds its own
            text = line.strip()
            if text == "":
                continue
            lines.append(text)
    return lines


def main() -> None:
    """
    Print the packing list from the file packing.txt.
    """
    for text in read_lines("packing.txt"):
        print(text)


if __name__ == "__main__":
    main()
