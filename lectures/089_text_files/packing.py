"""
Read a packing list for a journey from a file and show it.
"""

import items

PACKING_FILE = "packing.txt"  # one thing on each line, behind its count


def read_lines(name: str) -> list[str]:
    """
    Read the lines of a file into a list, also the empty ones.
    """
    lines: list[str] = []

    # iterate over the lines, without a mode open only reads
    with open(name, encoding="utf-8") as file:
        for line in file:
            # remove the "\n" of the line, print adds its own
            lines.append(line.strip())

    # expose the lines, the file is closed
    return lines


def main() -> None:
    """
    Print the packing list from the file packing.txt, or say that it is missing.
    A wrong line is named with its number, and the program goes on.
    """
    # file must exist, only the call that can fail stands in try
    try:
        lines = read_lines(PACKING_FILE)
    except FileNotFoundError:
        # warn the user, there is no list to show
        warning_message = f"The file {PACKING_FILE} is missing."
        print(warning_message)
        return

    # iterate over all lines, the empty ones only count
    for number, line in enumerate(lines, start=1):
        if not line:
            continue

        # line must have the right form, parse_item raises the error
        try:
            count, name = items.parse_item(line)
        except ValueError as error:
            # warn the user, the next line may be right
            warning_message = f'line {number}: "{line}": {error}'
            print(warning_message)
            continue

        # show the item
        print(f"{count} x {name}")


if __name__ == "__main__":
    main()
