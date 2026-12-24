"""
Move two reports with the same file name into one folder, and lose neither of them.
"""

import pathlib
import tempfile


def move_file(source: pathlib.Path, folder: pathlib.Path) -> bool:
    """
    Move a file into a folder, unless a file with its name is already there.
    """
    # exist_ok=True accepts a folder that is already there
    folder.mkdir(exist_ok=True)
    target = folder / source.name

    # on Linux, rename replaces an existing file without a message
    if target.exists():
        return False
    source.rename(target)
    return True


def main() -> None:
    """
    Write two reports with the same name, move them and show which reports are left.
    """
    # the temporary folder is new in each run and is removed at the end
    with tempfile.TemporaryDirectory() as directory:
        base = pathlib.Path(directory)
        for office, sales in [("north", 120), ("south", 95)]:
            source = base / office / "report.txt"
            source.parent.mkdir()
            source.write_text(f"sales in the {office}: {sales}", encoding="utf-8")
            moved = move_file(source=source, folder=base / "archive")
            print(f"{office} moved: {moved}")

        # each file that is still there, with its text
        for folder in sorted(base.iterdir()):
            for path in sorted(folder.iterdir()):
                print(f"{folder.name}/{path.name}: {path.read_text(encoding='utf-8')}")


if __name__ == "__main__":
    main()
