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

    def test_same_title_and_day_are_equal(self) -> None:
        # the seats must play no part
        same_tour = tours.Tour(title="Harbour", day="Monday", seats=16)
        self.assertEqual(self.tour, same_tour)

        # title and day must both be the same
        later_tour = tours.Tour(title="Harbour", day="Friday", seats=2)
        other_tour = tours.Tour(title="Old Town", day="Monday", seats=2)
        self.assertNotEqual(self.tour, later_tour)
        self.assertNotEqual(self.tour, other_tour)

    def test_equal_tour_is_added_only_once(self) -> None:
        # add a tour to a plan that has only the tour of setUp
        planned_tours = [self.tour]
        new_tour = tours.Tour(title="Old Town", day="Friday", seats=20)
        added = tours.add_tour(planned_tours=planned_tours, new_tour=new_tour)
        self.assertTrue(expr=added, msg="the tour is new")

        # add one with the title and the day of the first tour, it must be refused
        same_tour = tours.Tour(title="Harbour", day="Monday", seats=16)
        added_again = tours.add_tour(planned_tours=planned_tours, new_tour=same_tour)
        self.assertFalse(expr=added_again, msg="the tour is planned already")
        self.assertEqual(planned_tours, [self.tour, new_tour])

    def test_number_is_no_tour(self) -> None:
        self.assertNotEqual(self.tour, 12)

    def test_length_is_the_number_of_people(self) -> None:
        self.tour.sign_up("Ada")
        self.assertEqual(len(self.tour), 1)

    def test_list_shows_the_values(self) -> None:
        self.assertEqual(str([self.tour]), '[Tour("Harbour", "Monday", 2)]')
