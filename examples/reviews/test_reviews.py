import unittest

import reviews


class TestReviews(unittest.TestCase):
    def test_two_people(self) -> None:
        self.assertEqual(reviews.get_pairs(["Ada", "Ben"]), [("Ada", "Ben"), ("Ben", "Ada")])

    def test_one_person(self) -> None:
        self.assertEqual(reviews.get_pairs(["Ada"]), [])

    def test_no_people(self) -> None:
        self.assertEqual(reviews.get_pairs([]), [])
