"""
Test the chores with one that is due again after 30 days.
"""

import datetime
import unittest

import chores


class TestChores(unittest.TestCase):
    """
    Chores test fixture.
    """

    def setUp(self) -> None:
        # create a chore that is due again on 31 March
        self.chore = chores.Chore(
            name="Clean the water filter",
            days=30,
            last_done=datetime.date(2027, 3, 1),
        )

    def test_is_due_is_false_one_day_early(self) -> None:
        early_day = datetime.date(2027, 3, 30)
        self.assertFalse(expr=self.chore.is_due(early_day), msg="29 days are not enough")

    def test_is_due_is_true_after_the_days(self) -> None:
        due_day = datetime.date(2027, 3, 31)
        self.assertTrue(expr=self.chore.is_due(due_day), msg="30 days have passed")

    def test_is_due_stays_true_later(self) -> None:
        late_day = datetime.date(2027, 4, 15)
        self.assertTrue(expr=self.chore.is_due(late_day), msg="the chore is late")
