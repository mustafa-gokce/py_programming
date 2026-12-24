import unittest

import battery


class TestBattery(unittest.TestCase):
    def setUp(self) -> None:
        self.small = battery.Battery(70)

    def test_use(self) -> None:
        self.small.use(20)
        self.assertEqual(self.small.percent, 50)

    def test_charge(self) -> None:
        self.small.charge(20)
        self.assertEqual(self.small.percent, 90)

    def test_two_objects(self) -> None:
        large = battery.Battery(40)
        self.small.use(20)
        self.assertEqual(large.percent, 40)

    def test_new_refused(self) -> None:
        with self.assertRaises(ValueError):
            battery.Battery(120)
        with self.assertRaises(ValueError):
            battery.Battery(-5)

    def test_use_refused(self) -> None:
        with self.assertRaises(ValueError):
            self.small.use(80)
        with self.assertRaises(ValueError):
            self.small.use(-50)

    def test_charge_limits(self) -> None:
        self.small.charge(50)
        self.assertEqual(self.small.percent, 100)
        with self.assertRaises(ValueError):
            self.small.charge(-200)

    def test_text(self) -> None:
        self.assertEqual(str(self.small), "70 %")
