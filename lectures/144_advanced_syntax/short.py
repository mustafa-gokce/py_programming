"""
Show two short forms that other programs use, each beside the long one.
"""

PRODUCTS = (("cheese", 6.5), ("bread", 2.4), ("apples", 3.2))  # names, prices in euros
ORDER_TOTALS = (24.0, 42.0)  # euros, one on each side of the limit
DELIVERY_FEE = 4.5  # euros
FREE_DELIVERY_TOTAL = 30.0  # euros, from this total on the delivery is free


def get_price(product: tuple[str, float]) -> float:
    """
    Get the price of a product, which is its second value.
    """
    return product[1]


def get_fee(total: float) -> float:
    """
    Get the delivery fee of an order, in the long form with if and else.
    """
    if total >= FREE_DELIVERY_TOTAL:
        fee = 0.0
    else:
        fee = DELIVERY_FEE

    # expose the fee
    return fee


def get_short_fee(total: float) -> float:
    """
    Get the same fee on one line, the first value belongs to a true condition.
    """
    return 0.0 if total >= FREE_DELIVERY_TOTAL else DELIVERY_FEE


def main() -> None:
    """
    Print the products by price and two delivery fees, in the long and the short form.
    """
    print(sorted(PRODUCTS, key=get_price))

    # sort them again, lambda makes a function without a name
    print(sorted(PRODUCTS, key=lambda product: product[1]))

    # iterate over the orders, both forms must give the same fee
    for total in ORDER_TOTALS:
        print(f"order {total}: fee {get_fee(total)}, short form {get_short_fee(total)}")


if __name__ == "__main__":
    main()
