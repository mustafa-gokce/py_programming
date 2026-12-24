"""
Test the check of the glass panes.
"""

import unittest

import panes


class TestPanes(unittest.TestCase):
    """
    Glass panes test fixture.
    """

    def test_area_is_in_square_metres(self) -> None:
        self.assertAlmostEqual(panes.get_area((500, 800)), 0.89)

    def test_difference_is_never_negative(self) -> None:
        differences = panes.get_differences(
            ordered_sides=(500, 800, 1250),
            measured_sides=(501, 800, 1246),
        )
        self.assertEqual(differences, [1, 0, 4])

    def test_missing_side_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            panes.get_differences(ordered_sides=(500, 800), measured_sides=(501,))

    def test_one_wrong_side_is_too_much(self) -> None:
        self.assertTrue(expr=panes.is_accepted([1, 0, 2]), msg="2 mm are allowed")
        self.assertFalse(expr=panes.is_accepted([1, 0, 3]), msg="3 mm are too much")
