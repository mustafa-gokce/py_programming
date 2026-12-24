"""
Test the start of the service with right and wrong settings.
"""

import pathlib
import tempfile
import unittest

import service

VALID_TEXT = '{"port": 8080}'  # settings that the service accepts
STARTED_MESSAGE = "The service starts on port 8080."  # answer to these settings

# settings without a port, with letters in the port and with a missing end
WRONG_TEXTS = ('{"host": "127.0.0.1"}', '{"port": "80x0"}', '{"port": ')

# settings with a port outside of the limits, each with its answer
OUTSIDE_PORTS = (
    ('{"port": 80}', "Not started: port 80 is not between 1024 and 65535."),
    ('{"port": 70000}', "Not started: port 70000 is not between 1024 and 65535."),
)


class TestService(unittest.TestCase):
    """
    Service test fixture.
    """

    def setUp(self) -> None:
        self.temporary_folder = tempfile.TemporaryDirectory()  # folder of one test
        folder = pathlib.Path(self.temporary_folder.name)
        self.settings_path = folder / "service.json"  # file that start writes
        self.lock_path = folder / "service.lock"  # file that must be gone at the end

    def tearDown(self) -> None:
        self.temporary_folder.cleanup()

    def start(self, text: str) -> str:
        """
        Start the service with this text in its settings file, and get the message.
        """
        self.settings_path.write_text(text, encoding="utf-8")

        # expose the message
        return service.start_service(
            settings_path=self.settings_path,
            lock_path=self.lock_path,
        )

    def test_valid_port_starts_the_service(self) -> None:
        self.assertEqual(self.start(VALID_TEXT), STARTED_MESSAGE)
        self.assertFalse(expr=self.lock_path.exists(), msg="the lock file is left")

    def test_settings_need_a_whole_number(self) -> None:
        for text in WRONG_TEXTS:
            with self.subTest(text=text):
                self.assertEqual(self.start(text), service.PORT_MESSAGE)

    def test_port_outside_the_limits_is_refused(self) -> None:
        for text, message in OUTSIDE_PORTS:
            with self.subTest(text=text):
                self.assertEqual(self.start(text), message)

    def test_missing_file_leaves_no_lock(self) -> None:
        # start without a settings file, the caller must get the error
        with self.assertRaises(FileNotFoundError):
            service.start_service(
                settings_path=self.settings_path,
                lock_path=self.lock_path,
            )

        # the lock file must be gone, or no later start would work
        self.assertFalse(expr=self.lock_path.exists(), msg="the lock file is left")

    def test_second_start_is_refused(self) -> None:
        self.lock_path.write_text("starting\n", encoding="utf-8")
        self.assertEqual(self.start(VALID_TEXT), service.LOCK_MESSAGE)
