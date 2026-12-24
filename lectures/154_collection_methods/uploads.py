"""
Keep the files that wait for their upload, and their sizes in megabytes.
"""

CANCELLED_FILE = "film.mp4"  # file that waits, but is not needed after all


def add_files(names: list[str], sizes: dict[str, int], new_sizes: dict[str, int]) -> None:
    """
    Add files at the end of the list.
    A file that waits already keeps its place and gets its new size.
    """
    # add the names that do not wait yet, extend adds each one
    names.extend([name for name in new_sizes if name not in sizes])

    # keep the new sizes, update also replaces the value of a known key
    sizes.update(new_sizes)


def take_next(names: list[str], sizes: dict[str, int]) -> tuple[str, int]:
    """
    Take the first file out of the list and get its name and its size.
    """
    # take the name and the size, pop removes a value and returns it
    name = names.pop(0)
    size = sizes.pop(name)

    # expose the file
    return name, size


def main() -> None:
    """
    Change the files that wait, then upload one after the other.
    """
    names = ["photo.jpg", CANCELLED_FILE, "report.pdf"]
    sizes = {"photo.jpg": 4, CANCELLED_FILE: 850, "report.pdf": 2}

    # add two files, the report waits already
    add_files(names=names, sizes=sizes, new_sizes={"report.pdf": 3, "map.png": 6})
    print(f"Waiting: {names}")

    # add up the sizes, values gives them without their keys
    print(f"Together: {sum(sizes.values())} MB")

    # exchange two places, the right side is read first
    names[0], names[2] = names[2], names[0]
    print(f"Report first: {names}")

    # remove the cancelled file, del removes a key with its value
    names.remove(CANCELLED_FILE)
    del sizes[CANCELLED_FILE]

    # upload the files, an empty list counts as false and ends the loop
    while names:
        name, size = take_next(names=names, sizes=sizes)
        print(f"Uploaded: {name}, {size} MB, still waiting: {len(names)}")


if __name__ == "__main__":
    main()
