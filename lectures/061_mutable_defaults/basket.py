"""
Put items into the shopping baskets of an online shop.
"""


def get_basket(item: str, basket: list[str] | None = None) -> list[str]:
    """
    Get the basket with the item added to it, a new basket when none is given.
    """
    # create a new basket, all calls would share a default list
    if basket is None:
        basket = []

    # add the item at the end
    basket.append(item)

    # expose the basket
    return basket


def main() -> None:
    """
    Fill the baskets of two customers, then add one more item to the first basket.
    """
    first_basket = get_basket("bread")
    second_basket = get_basket("milk")
    print(f"First basket: {first_basket}")
    print(f"Second basket: {second_basket}")

    # add an item to the first basket, the call gives this list
    first_basket = get_basket(item="eggs", basket=first_basket)
    print(f"First basket with eggs: {first_basket}")


if __name__ == "__main__":
    main()
