"""
Keep the charge of a battery in an object.
"""

MAXIMUM_PERCENT = 100  # charge of a full battery


class Battery:
    """
    A battery that knows how full it is.
    """

    def __init__(self, percent: int) -> None:
        """
        Create a battery with its charge, from 0 to 100.
        """
        if percent < 0 or percent > MAXIMUM_PERCENT:
            warning_message = f"{percent} is not between 0 and {MAXIMUM_PERCENT}"
            raise ValueError(warning_message)

        # keep the charge
        self.percent = percent  # charge from 0 to 100

    def __str__(self) -> str:
        """
        Get the charge as a text, such as 70 %.
        """
        return f"{self.percent} %"

    def use(self, amount: int) -> None:
        """
        Take an amount of percent out of the battery.
        """
        if amount < 0 or amount > self.percent:
            warning_message = f"{amount} is not between 0 and {self.percent}"
            raise ValueError(warning_message)

        # take the amount out
        self.percent -= amount

    def charge(self, amount: int) -> None:
        """
        Put an amount of percent into the battery.
        """
        if amount < 0:
            warning_message = f"{amount} is negative"
            raise ValueError(warning_message)

        # add the amount, a full battery takes no more
        self.percent = min(self.percent + amount, MAXIMUM_PERCENT)


def main() -> None:
    """
    Create two batteries and show how full each one is.
    """
    small_battery = Battery(70)
    large_battery = Battery(40)

    # notify the user, each battery has its own charge
    print(f"small: {small_battery}")
    print(f"large: {large_battery}")


if __name__ == "__main__":
    main()
