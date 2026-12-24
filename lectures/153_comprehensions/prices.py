"""
Compare the price lists of two suppliers of office material.
"""

# products of the first supplier: name, category and price in euros
FIRST_ROWS = (
    ("copy paper", "paper", "4.20"),
    ("envelopes", "paper", "3.10"),
    ("toner", "printer", "38.50"),
)

# products of the second supplier, in the same three columns
SECOND_ROWS = (
    ("copy paper", "paper", "3.90"),
    ("toner", "printer", "41.00"),
    ("stapler", "tools", "7.80"),
)


def get_prices(rows: tuple[tuple[str, str, str], ...]) -> dict[str, float]:
    """
    Get the price of each product, with its name as the key.
    """
    # expose the prices, braces with a colon build a dictionary
    return {name: float(price) for name, _, price in rows}


def get_categories(rows: tuple[tuple[str, str, str], ...]) -> set[str]:
    """
    Get the categories of the products, each one once.
    """
    # expose the categories, braces without a colon build a set
    return {category for _, category, _ in rows}


def get_lowest(
    first_prices: dict[str, float],
    second_prices: dict[str, float],
) -> dict[str, float]:
    """
    Get the lower price of each product that is in both price lists.
    """
    # find the common names with &, sorted gives them a fixed order
    names = sorted(set(first_prices) & set(second_prices))

    # expose the lower price of each name
    return {name: min(first_prices[name], second_prices[name]) for name in names}


def main() -> None:
    """
    Print both price lists, the lower prices, all products and all categories.
    """
    first_prices = get_prices(FIRST_ROWS)
    second_prices = get_prices(SECOND_ROWS)
    lowest_prices = get_lowest(first_prices=first_prices, second_prices=second_prices)

    # show both price lists, then the lower prices
    print(f"First supplier: {first_prices}")
    print(f"Second supplier: {second_prices}")
    print(f"Lower price: {lowest_prices}")

    # show every product once, | puts two sets together
    print(f"All products: {sorted(set(first_prices) | set(second_prices))}")

    # show every category once
    categories = get_categories(FIRST_ROWS) | get_categories(SECOND_ROWS)
    print(f"Categories: {sorted(categories)}")


if __name__ == "__main__":
    main()
