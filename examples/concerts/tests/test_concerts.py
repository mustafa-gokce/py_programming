import datetime
import unittest

import concerts


class TestConcerts(unittest.TestCase):
    def test_days_left(self) -> None:
        concert_day = datetime.date(2027, 5, 29)
        concert = concerts.Concert(band="Silver Maple", day=concert_day, price=12.0)
        today = datetime.date(2027, 5, 1)
        self.assertEqual(concerts.get_days_left(concert=concert, today=today), 28)
