"""
Divide an amount of cents into as few coins as possible.
This version has a bug on purpose.
"""

COINS = (50, 20, 10, 5, 2, 1)  # cents, the largest coin first


def get_coins(cents: int) -> list[int]:
    """
    Get the coins that add up to the amount.
    """
    coins: list[int] = []
    rest = cents
    for coin in COINS:
        while rest > coin:
            coins.append(coin)
            rest -= coin

    # expose the coins
    return coins


def get_text(cents: int) -> str:
    """
    Get the coins for the amount as one line of text.
    """
    text = ""
    for coin in get_coins(cents):
        text += f"{coin} "

    # expose the text without the space behind the last coin
    return text.strip()


def main() -> None:
    """
    Ask for an amount and print its coins.
    """
    cents = int(input("Amount in cents: "))
    print(get_text(cents))


if __name__ == "__main__":
    main()
