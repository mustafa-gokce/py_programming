"""
Test the settings in a temporary folder.
"""

import pathlib
import tempfile
import unittest

import settings


class TestSettings(unittest.TestCase):
    def test_values_are_loaded(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "settings.json"
            values = {"name": "Ada", "colour": "green", "font_size": 14}
            settings.save_settings(path=path, values=values)
            self.assertEqual(settings.load_settings(path), values)

    def test_folder_is_created(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "data" / "settings.json"
            values = {"name": "Ada"}
            settings.save_settings(path=path, values=values)
            self.assertEqual(settings.load_settings(path), values)

    def test_missing_file_raises(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "settings.json"
            with self.assertRaises(FileNotFoundError):
                settings.load_settings(path)
