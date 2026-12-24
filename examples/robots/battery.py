"""
Keep the charge of a battery in an object.
"""


class Battery:
    """
    A battery that knows how full it is.
    """

    def __init__(self, percent: int) -> None:
        self.percent = percent

    def use(self, amount: int) -> None:
        """
        Take an amount of percent out of the battery.
        """
        self.percent -= amount

    def charge(self, amount: int) -> None:
        """
        Put an amount of percent into the battery.
        """
        self.percent += amount


def main() -> None:
    """
    Create two batteries and show how full each one is.
    """
    small = Battery(70)
    large = Battery(40)
    print(f"small: {small.percent} %")
    print(f"large: {large.percent} %")


if __name__ == "__main__":
    main()
