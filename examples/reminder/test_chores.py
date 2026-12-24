import datetime
import unittest

import chores


class TestChores(unittest.TestCase):
    def setUp(self) -> None:
        self.chore = chores.Chore(name="Clean the water filter", days=30, last_done=datetime.date(2027, 3, 1))

    def test_is_due_is_false_one_day_early(self) -> None:
        self.assertFalse(expr=self.chore.is_due(datetime.date(2027, 3, 30)), msg="29 days are not enough")

    def test_is_due_is_true_after_the_days(self) -> None:
        self.assertTrue(expr=self.chore.is_due(datetime.date(2027, 3, 31)), msg="30 days have passed")

    def test_is_due_stays_true_later(self) -> None:
        self.assertTrue(expr=self.chore.is_due(datetime.date(2027, 4, 15)), msg="the chore is late")
