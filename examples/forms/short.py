"""
Show two short forms that other programs use, each beside the long one.
"""

DELIVERY_FEE = 4.5
FREE_DELIVERY_TOTAL = 30.0


def get_price(product: tuple[str, float]) -> float:
    """
    Get the price of a product, which is its second value.
    """
    return product[1]


def main() -> None:
    """
    Print products sorted by price and the delivery fees of two orders, with the long and the short form.
    """
    products = [("cheese", 6.5), ("bread", 2.4), ("apples", 3.2)]
    print(sorted(products, key=get_price))

    # lambda makes a function without a name: the parameter, a colon and the result
    print(sorted(products, key=lambda product: product[1]))

    # one order below the limit for free delivery and one above it
    for total in [24.0, 42.0]:
        if total >= FREE_DELIVERY_TOTAL:
            fee = 0.0
        else:
            fee = DELIVERY_FEE

        # the same decision in one line: the first value if the condition is true, else the second
        short_fee = 0.0 if total >= FREE_DELIVERY_TOTAL else DELIVERY_FEE
        print(f"order {total}: fee {fee}, short form {short_fee}")


if __name__ == "__main__":
    main()
