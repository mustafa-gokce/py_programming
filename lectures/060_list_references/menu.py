"""
Show the menus of a canteen for today and for tomorrow.
"""


def add_dish(menu: list[str], dish: str) -> None:
    """
    Add a dish to the end of the menu.
    """
    # change the list of the caller, menu is no copy of it
    menu.append(dish)


def main() -> None:
    """
    Plan tomorrow's menu from a copy of today's menu, then add a dish to today's menu.
    """
    today_menu = ["soup", "pasta", "salad"]

    # create a copy with list, the menu of today must stay as it is
    tomorrow_menu = list(today_menu)
    tomorrow_menu.append("cake")
    print(f"Today: {today_menu}")
    print(f"Tomorrow: {tomorrow_menu}")

    # add a dish to today's menu, the function returns nothing
    add_dish(menu=today_menu, dish="bread")
    print(f"Today with bread: {today_menu}")


if __name__ == "__main__":
    main()
