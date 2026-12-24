import unittest

import pages


class TestPages(unittest.TestCase):
    def test_table_with_total(self) -> None:
        expected = "month    units\n2027-01     40  ####\n2027-02     25  ##\ntotal       65"
        self.assertEqual(pages.get_text({"2027-01": 40, "2027-02": 25}), expected)
