"""
Test the page of the poll without a server.
"""

import unittest

import page
import settings

NO_VOTES = {"Monday": 0, "Wednesday": 0, "Friday": 0}  # votes of a new poll


class TestPage(unittest.TestCase):
    """
    Poll page test fixture.
    """

    def test_page_begins_with_the_question(self) -> None:
        self.assertIn(f"<h1>{settings.QUESTION}</h1>", page.get_page(NO_VOTES))

    def test_page_has_a_button_for_each_day(self) -> None:
        text = page.get_page(NO_VOTES)
        for day in settings.DAYS:
            with self.subTest(day=day):
                self.assertIn(f"<button>{day}</button>", text)

    def test_button_sends_its_day_with_post(self) -> None:
        text = page.get_page(NO_VOTES)
        self.assertIn('<form method="post" action="/vote">', text)
        self.assertIn('<input type="hidden" name="day" value="Friday">', text)

    def test_bar_has_one_sign_for_each_vote(self) -> None:
        text = page.get_page({"Monday": 3, "Wednesday": 1, "Friday": 0})
        self.assertIn("<button>Monday</button> ### 3", text)
        self.assertIn("<button>Wednesday</button> # 1", text)
