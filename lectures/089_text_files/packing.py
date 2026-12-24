"""
Write a packing list for a journey into a file.
"""

PACKING_FILE = "packing.txt"  # one thing on each line, behind its count


def main() -> None:
    """
    Write three lines of the list into the file packing.txt.
    """
    # write the list, "w" replaces what the file holds
    with open(PACKING_FILE, "w", encoding="utf-8") as file:
        file.write("1 passport\n")
        file.write("3 warm socks\n")
        file.write("1 rain jacket\n")

    # notify the user, the block of with has closed the file
    print(f"saved in {PACKING_FILE}")


if __name__ == "__main__":
    main()
