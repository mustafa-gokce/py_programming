"""
Test the settings in a temporary folder.
"""

import pathlib
import tempfile
import unittest

import settings


class TestSettings(unittest.TestCase):
    """
    Settings test fixture.
    """

    def setUp(self) -> None:
        self.temporary_folder = tempfile.TemporaryDirectory()  # tearDown removes it

        # file of the settings, it does not exist yet
        self.path = pathlib.Path(self.temporary_folder.name) / "settings.json"

    def tearDown(self) -> None:
        self.temporary_folder.cleanup()

    def test_values_are_loaded(self) -> None:
        values = {"name": "Ada", "colour": "green", "font_size": 14}
        settings.save_settings(path=self.path, values=values)
        self.assertEqual(settings.load_settings(self.path), values)

    def test_folder_is_created(self) -> None:
        path = self.path.parent / "data" / "settings.json"
        values = {"name": "Ada"}
        settings.save_settings(path=path, values=values)
        self.assertEqual(settings.load_settings(path), values)

    def test_missing_file_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            settings.load_settings(self.path)
