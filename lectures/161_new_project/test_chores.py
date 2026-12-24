"""
Test the chores with one that is due again after 30 days.
"""

import datetime
import pathlib
import tempfile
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

    def test_mark_done_changes_only_the_named_chore(self) -> None:
        # create a new chore with the same date
        first_day = self.chore.last_done
        new_chore = chores.Chore(name="Descale the kettle", days=90, last_done=first_day)

        # mark the old one as done on 31 March
        due_day = datetime.date(2027, 3, 31)
        all_chores = [self.chore, new_chore]
        chores.mark_done(all_chores=all_chores, name=self.chore.name, day=due_day)

        # expect the new date only in the old one
        self.assertEqual(self.chore.last_done, due_day)
        self.assertEqual(new_chore.last_done, first_day)

    def test_saved_chores_are_loaded_again(self) -> None:
        # load without a file, then save one chore and load it again
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "chores.json"
            self.assertEqual(chores.load_chores(path), [])
            chores.save_chores(path=path, all_chores=[self.chore])
            all_chores = chores.load_chores(path)

        # expect one chore, its date must be a date again
        self.assertEqual(len(all_chores), 1)
        self.assertEqual(all_chores[0].last_done, self.chore.last_done)

        # expect the other values too, equal chores have equal values
        self.assertEqual(all_chores, [self.chore])
