"""
Test the pairs for teams of two, one and no people.
"""

import unittest

import reviews


class TestReviews(unittest.TestCase):
    def test_two_people_review_each_other(self) -> None:
        pairs = reviews.get_pairs(["Ada", "Ben"])
        self.assertEqual(pairs, [("Ada", "Ben"), ("Ben", "Ada")])

    def test_one_person_has_nobody_to_review(self) -> None:
        self.assertEqual(reviews.get_pairs(["Ada"]), [])

    def test_no_people_give_no_pairs(self) -> None:
        self.assertEqual(reviews.get_pairs([]), [])
