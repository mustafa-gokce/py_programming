"""
Put items into the shopping baskets of an online shop.
"""


def get_basket(item: str, basket: list[str] | None = None) -> list[str]:
    """
    Get the basket with the item added to it, a new basket when none is given.
    """
    # a default list would be created only once, so a new one is created here, in the call
    if basket is None:
        basket = []
    basket.append(item)
    return basket


def main() -> None:
    """
    Fill the baskets of two customers, then add one more item to the first basket.
    """
    first = get_basket("bread")
    second = get_basket("milk")
    print(f"First basket: {first}")
    print(f"Second basket: {second}")

    # with a basket as the second argument, the item goes into this list
    get_basket(item="eggs", basket=first)
    print(f"First basket with eggs: {first}")


if __name__ == "__main__":
    main()
