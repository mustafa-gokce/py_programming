"""
Test the line of a planet.
"""

import unittest

import planets


class TestPlanets(unittest.TestCase):
    def test_line_shows_moons_and_year(self) -> None:
        planet = {"name": "Mars", "moons": 2, "year_days": 687}
        self.assertEqual(planets.get_line(planet), "Mars: moons 2, year 687 days")
