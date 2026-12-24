"""
Move two reports with the same file name into one folder, and lose neither of them.
"""

import pathlib
import tempfile

REPORTS = (("north", 120), ("south", 95))  # office and its sales
ARCHIVE_FOLDER = "archive"  # folder for the moved reports
REPORT_NAME = "report.txt"  # name of each report


def move_file(source: pathlib.Path, folder: pathlib.Path) -> bool:
    """
    Move a file into a folder, unless a file with its name is already there.
    """
    # the name must be free, on Linux rename replaces a file silently
    target = folder / source.name
    if target.exists():
        return False

    # create the folder, exist_ok=True accepts one that is there
    folder.mkdir(exist_ok=True)

    # move the file
    source.rename(target)

    # expose the success
    return True


def main() -> None:
    """
    Write two reports with the same name, move them and show which reports are left.
    """
    # work in a temporary folder, it is removed at the end
    with tempfile.TemporaryDirectory() as directory:
        base = pathlib.Path(directory)
        for office, sales in REPORTS:
            source = base / office / REPORT_NAME
            source.parent.mkdir()
            source.write_text(f"sales in the {office}: {sales}", encoding="utf-8")

            # move the report and notify the user
            moved = move_file(source=source, folder=base / ARCHIVE_FOLDER)
            print(f"{office} moved: {moved}")

        # print each file that is left, with its text
        for folder in sorted(base.iterdir()):
            for path in sorted(folder.iterdir()):
                print(f"{folder.name}/{path.name}: {path.read_text(encoding='utf-8')}")


if __name__ == "__main__":
    main()
