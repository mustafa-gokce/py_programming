import unittest

import quiet


class TestQuiet(unittest.TestCase):
    def test_start(self) -> None:
        self.assertFalse(expr=quiet.is_quiet(21), msg="21 is not quiet")
        self.assertTrue(expr=quiet.is_quiet(22), msg="22 is quiet")

    def test_end(self) -> None:
        self.assertTrue(expr=quiet.is_quiet(5), msg="5 is quiet")
        self.assertFalse(expr=quiet.is_quiet(6), msg="6 is not quiet")
