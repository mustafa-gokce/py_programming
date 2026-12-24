import unittest

import pages


class TestPages(unittest.TestCase):
    def test_table_with_total(self) -> None:
        expected = "month    units\n2027-01     40  ####\n2027-02     25  ##\ntotal       65"
        self.assertEqual(pages.get_text({"2027-01": 40, "2027-02": 25}), expected)

    def test_title_is_escaped(self) -> None:
        page = pages.get_html(title="Meter report <draft>", totals={"2027-01": 40})
        self.assertIn("<h1>Meter report &lt;draft&gt;</h1>", page)
