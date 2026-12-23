"""
Check the function get_text of the module plural.
"""

import plural


def main() -> None:
    """
    Compare two results of get_text with the texts that we expect.
    """
    assert plural.get_text(count=1, one="file", many="files") == "1 file"
    assert plural.get_text(count=3, one="file", many="files") == "3 files"


if __name__ == "__main__":
    main()
