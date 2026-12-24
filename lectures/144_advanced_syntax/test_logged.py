"""
Test a function that has a decorator.
"""

import unittest

import logged


class TestLogged(unittest.TestCase):
    """
    Decorated function test fixture.
    """

    def test_decorated_function_gives_the_total(self) -> None:
        self.assertAlmostEqual(logged.get_total(price=2.5, count=4), 10.0)

    def test_new_function_gives_the_same_result(self) -> None:
        new_function = logged.logged(max)
        self.assertEqual(new_function(2, 5), 5)
