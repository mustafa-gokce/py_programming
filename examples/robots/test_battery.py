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

    def test_new_refused(self) -> None:
        with self.assertRaises(ValueError):
            battery.Battery(120)
        with self.assertRaises(ValueError):
            battery.Battery(-5)

    def test_use_refused(self) -> None:
        small = battery.Battery(70)
        with self.assertRaises(ValueError):
            small.use(80)
        with self.assertRaises(ValueError):
            small.use(-50)

    def test_charge_limits(self) -> None:
        small = battery.Battery(70)
        small.charge(50)
        self.assertEqual(small.percent, 100)
        with self.assertRaises(ValueError):
            small.charge(-200)

    def test_text(self) -> None:
        small = battery.Battery(70)
        self.assertEqual(str(small), "70 %")
