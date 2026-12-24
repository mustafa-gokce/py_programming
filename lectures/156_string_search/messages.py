"""
Take the errors and the levels out of the messages of a service.
"""

ERROR_START = "ERROR: "  # start of every message about an error

# messages of one day, the r keeps each backslash as it is
LOG_TEXT = r"""INFO: service started
ERROR: cannot read C:\new\table.csv
WARNING: disk almost full
ERROR: no answer from the printer
"""


def get_errors(text: str) -> list[str]:
    """
    Get the messages of all errors, without the word ERROR.
    """
    # find the errors, splitlines gives one string for each line
    lines = [line for line in text.splitlines() if line.startswith(ERROR_START)]

    # expose the errors, removeprefix cuts off a known start
    return [line.removeprefix(ERROR_START) for line in lines]


def get_level(line: str) -> str:
    """
    Get the level of a message, such as INFO, or an empty string for a line without one.
    """
    # line must have a level, find returns -1 when there is no match
    position = line.find(": ")
    if position == -1:
        return ""

    # expose the level
    return line[:position]


def main() -> None:
    """
    Print the levels, the errors and the errors that name a CSV file.
    """
    print(f"Levels: {[get_level(line) for line in LOG_TEXT.splitlines()]}")

    # iterate over the errors, each one gets its own line
    for error in get_errors(LOG_TEXT):
        print(f"Error: {error}")

        # notify the user about a CSV file, endswith looks at the end
        if error.endswith(".csv"):
            print("  this is about a CSV file")


if __name__ == "__main__":
    main()
