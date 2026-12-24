"""
Test the files that wait for their upload.
"""

import unittest

import uploads


class TestUploads(unittest.TestCase):
    """
    Uploads test fixture.
    """

    def setUp(self) -> None:
        self.names = ["photo.jpg", "report.pdf"]  # in the order of the upload
        self.sizes = {"photo.jpg": 4, "report.pdf": 2}  # megabytes of each file

    def test_new_file_waits_at_the_end(self) -> None:
        uploads.add_files(names=self.names, sizes=self.sizes, new_sizes={"map.png": 6})
        self.assertEqual(self.names, ["photo.jpg", "report.pdf", "map.png"])
        self.assertEqual(self.sizes, {"photo.jpg": 4, "report.pdf": 2, "map.png": 6})

    def test_known_file_keeps_its_place(self) -> None:
        uploads.add_files(names=self.names, sizes=self.sizes, new_sizes={"report.pdf": 3})
        self.assertEqual(self.names, ["photo.jpg", "report.pdf"])
        self.assertEqual(self.sizes, {"photo.jpg": 4, "report.pdf": 3})

    def test_first_file_is_taken_out(self) -> None:
        next_file = uploads.take_next(names=self.names, sizes=self.sizes)
        self.assertEqual(next_file, ("photo.jpg", 4))
        self.assertEqual(self.names, ["report.pdf"])
        self.assertEqual(self.sizes, {"report.pdf": 2})

    def test_empty_list_has_no_next_file(self) -> None:
        with self.assertRaises(IndexError):
            uploads.take_next(names=[], sizes={})
