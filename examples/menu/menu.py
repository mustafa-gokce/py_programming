"""
Show the menus of a canteen for today and for tomorrow.
"""


def add_dish(menu: list[str], dish: str) -> None:
    """
    Add a dish to the end of the menu.
    """
    # menu refers to the list of the caller, not to a copy of it
    menu.append(dish)


def main() -> None:
    """
    Plan the menu of tomorrow from a copy of today's menu, then add a dish to today's menu.
    """
    today = ["soup", "pasta", "salad"]

    # list makes a new list with the same values, so today stays as it is
    tomorrow = list(today)
    tomorrow.append("cake")
    print(f"Today: {today}")
    print(f"Tomorrow: {tomorrow}")

    # the function changes the list that it gets, so it returns nothing
    add_dish(menu=today, dish="bread")
    print(f"Today with bread: {today}")


if __name__ == "__main__":
    main()
