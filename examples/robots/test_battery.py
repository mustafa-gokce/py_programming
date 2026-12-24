import unittest

import battery


class TestBattery(unittest.TestCase):
    def test_use(self) -> None:
        small = battery.Battery(70)
        small.use(20)
        self.assertEqual(small.percent, 50)

    def test_charge(self) -> None:
        small = battery.Battery(70)
        small.charge(20)
        self.assertEqual(small.percent, 90)

    def test_two_objects(self) -> None:
        small = battery.Battery(70)
        large = battery.Battery(40)
        small.use(20)
        self.assertEqual(large.percent, 40)
