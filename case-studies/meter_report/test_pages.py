"""
Test the texts that the report shows and writes.
"""

import unittest

import pages


class TestPages(unittest.TestCase):
    """
    Report pages test fixture.
    """

    def test_table_ends_with_the_total(self) -> None:
        table = "month    units\n2027-01     40  ####\n2027-02     25  ##\ntotal       65"
        self.assertEqual(pages.get_text({"2027-01": 40, "2027-02": 25}), table)

    def test_title_is_escaped(self) -> None:
        page = pages.get_html(title="Meter report <draft>", totals={"2027-01": 40})
        self.assertIn("<h1>Meter report &lt;draft&gt;</h1>", page)
