"""
Read a packing list for a journey from a file and show it.
"""

import items


def read_lines(name: str) -> list[str]:
    """
    Read the lines of a file into a list, also the empty ones.
    """
    lines: list[str] = []

    # without a mode, open reads the file, and for takes one line at a time
    with open(name, encoding="utf-8") as file:
        for line in file:
            # strip removes the "\n" of the line, because print adds its own
            lines.append(line.strip())
    return lines


def main() -> None:
    """
    Print the packing list from the file packing.txt, or say that it is missing.
    A wrong line is named with its number, and the program goes on.
    """
    # in try stands only the call that may fail
    try:
        lines = read_lines("packing.txt")
    except FileNotFoundError:
        print("The file packing.txt is missing.")
        return

    # empty lines stay in the list, so the numbers are those of the editor
    for number, line in enumerate(lines, start=1):
        if line == "":
            continue

        # parse_item raises the error, and here it is caught
        try:
            count, name = items.parse_item(line)
        except ValueError as error:
            print(f'line {number}: "{line}": {error}')
            continue
        print(f"{count} x {name}")


if __name__ == "__main__":
    main()
