"""
Test the guided tours.
"""

import unittest

import tours


class TestTour(unittest.TestCase):
    """
    Guided tours test fixture.
    """

    def test_line_of_text_becomes_a_tour(self) -> None:
        tour = tours.Tour.from_text("Harbour; Monday; 12")
        self.assertEqual(tour.title, "Harbour")
        self.assertEqual(tour.day, "Monday")
        self.assertEqual(tour.seats, 12)

    def test_line_without_seats_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            tours.Tour.from_text("Harbour; Monday")

    def test_next_tour_gets_the_next_number(self) -> None:
        first_tour = tours.Tour(title="Harbour", day="Monday", seats=2)
        second_tour = tours.Tour(title="Old Town", day="Friday", seats=20)
        self.assertEqual(second_tour.number, first_tour.number + 1)
