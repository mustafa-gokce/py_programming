"""
Test the quiet time on both sides of its two boundaries.
"""

import unittest

import quiet


class TestQuiet(unittest.TestCase):
    def test_start_belongs_to_the_quiet_time(self) -> None:
        self.assertFalse(expr=quiet.is_quiet(21), msg="21 is not quiet")
        self.assertTrue(expr=quiet.is_quiet(22), msg="22 is quiet")

    def test_end_is_outside_of_the_quiet_time(self) -> None:
        self.assertTrue(expr=quiet.is_quiet(5), msg="5 is quiet")
        self.assertFalse(expr=quiet.is_quiet(6), msg="6 is not quiet")
