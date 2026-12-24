"""
Test the days that are left until a concert, and the order of the concerts.
"""

import datetime
import unittest

import concerts


class TestConcerts(unittest.TestCase):
    """
    Concert list test fixture.
    """

    def test_days_are_counted(self) -> None:
        concert_day = datetime.date(2027, 5, 29)
        concert = concerts.Concert(band="Silver Maple", day=concert_day, price=12.0)
        today = datetime.date(2027, 5, 1)
        self.assertEqual(concerts.get_days_left(concert=concert, today=today), 28)

    def test_order_follows_the_option(self) -> None:
        # create two concerts, the later one costs less
        june_day = datetime.date(2027, 6, 5)
        june_concert = concerts.Concert(band="Blue Harbor", day=june_day, price=24.0)
        july_day = datetime.date(2027, 7, 3)
        july_concert = concerts.Concert(band="Silver Maple", day=july_day, price=12.0)
        both_concerts = [july_concert, june_concert]

        # expect the earlier day first
        concerts_by_day = concerts.get_ordered_concerts(
            concerts=both_concerts,
            by_price=False,
        )
        self.assertEqual(concerts_by_day, [june_concert, july_concert])

        # expect the lower price first
        concerts_by_price = concerts.get_ordered_concerts(
            concerts=both_concerts,
            by_price=True,
        )
        self.assertEqual(concerts_by_price, [july_concert, june_concert])
