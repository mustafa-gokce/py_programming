"""
Test the guided tours.
"""

import unittest

import tours


class TestTour(unittest.TestCase):
    """
    Guided tours test fixture.
    """

    def setUp(self) -> None:
        self.tour = tours.Tour(title="Harbour", day="Monday", seats=2)  # two free seats

    def test_line_of_text_becomes_a_tour(self) -> None:
        tour = tours.Tour.from_text("Harbour; Monday; 12")
        self.assertEqual(tour.title, "Harbour")
        self.assertEqual(tour.day, "Monday")
        self.assertEqual(tour.seats, 12)

    def test_line_without_seats_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            tours.Tour.from_text("Harbour; Monday")

    def test_next_tour_gets_the_next_number(self) -> None:
        next_tour = tours.Tour(title="Old Town", day="Friday", seats=20)
        self.assertEqual(next_tour.number, self.tour.number + 1)

    def test_title_cannot_be_changed(self) -> None:
        with self.assertRaises(AttributeError):
            self.tour.title = "Tower"

    def test_full_tour_takes_nobody(self) -> None:
        # sign up one person, one seat stays free
        self.tour.sign_up("Ada")
        self.assertEqual(self.tour.free_seats, 1)

        # the tour must be full after the second person
        self.tour.sign_up("Ben")
        with self.assertRaises(ValueError):
            self.tour.sign_up("Cleo")

    def test_too_few_seats_are_refused(self) -> None:
        # a new tour must have a seat
        with self.assertRaises(ValueError):
            tours.Tour(title="Harbour", day="Monday", seats=0)

        # take one of two seats away, both have a person
        self.tour.sign_up("Ada")
        self.tour.sign_up("Ben")
        with self.assertRaises(ValueError):
            self.tour.seats = 1

        # the number of seats must be the old one
        self.assertEqual(self.tour.seats, 2)
