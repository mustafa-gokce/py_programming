import unittest

import page


class TestPage(unittest.TestCase):
    def test_page_has_a_button_for_each_day(self) -> None:
        text = page.get_page({"Monday": 0, "Wednesday": 0, "Friday": 0})
        for day in ["Monday", "Wednesday", "Friday"]:
            self.assertIn(f"<button>{day}</button>", text)

    def test_button_sends_its_day_with_post(self) -> None:
        text = page.get_page({"Monday": 0, "Wednesday": 0, "Friday": 0})
        self.assertIn('<form method="post" action="/vote">', text)
        self.assertIn('<input type="hidden" name="day" value="Friday">', text)

    def test_bar_has_one_sign_for_each_vote(self) -> None:
        text = page.get_page({"Monday": 3, "Wednesday": 1, "Friday": 0})
        self.assertIn("<button>Monday</button> ### 3", text)
        self.assertIn("<button>Wednesday</button> # 1", text)
