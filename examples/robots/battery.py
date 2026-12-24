"""
Keep the charge of a battery in an object.
"""


class Battery:
    """
    A battery that knows how full it is.
    """

    def __init__(self, percent: int) -> None:
        if percent < 0 or percent > 100:
            raise ValueError(f"{percent} is not between 0 and 100")
        self.percent = percent

    def __str__(self) -> str:
        return f"{self.percent} %"

    def use(self, amount: int) -> None:
        """
        Take an amount of percent out of the battery.
        """
        if amount < 0 or amount > self.percent:
            raise ValueError(f"{amount} is not between 0 and {self.percent}")
        self.percent -= amount

    def charge(self, amount: int) -> None:
        """
        Put an amount of percent into the battery.
        """
        if amount < 0:
            raise ValueError(f"{amount} is negative")
        self.percent = min(self.percent + amount, 100)


def main() -> None:
    """
    Create two batteries and show how full each one is.
    """
    small = Battery(70)
    large = Battery(40)
    print(f"small: {small}")
    print(f"large: {large}")


if __name__ == "__main__":
    main()
