"""
Write a packing list for a journey into a file.
"""


def main() -> None:
    """
    Write three lines of the list into the file packing.txt.
    """
    # "w" creates the file, or replaces what it holds
    with open("packing.txt", "w", encoding="utf-8") as file:
        file.write("1 passport\n")
        file.write("3 warm socks\n")
        file.write("1 rain jacket\n")

    # here the block of with has ended, so the file is closed
    print("saved in packing.txt")


if __name__ == "__main__":
    main()
