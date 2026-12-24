"""
Keep the charge of a battery in an object.
"""


class Battery:
    """
    A battery that knows how full it is.
    """

    def __init__(self, percent: int) -> None:
        """
        Create a battery with its charge, from 0 to 100.
        """
        self.percent = percent  # charge from 0 to 100


def main() -> None:
    """
    Create two batteries and show how full each one is.
    """
    small_battery = Battery(70)
    large_battery = Battery(40)

    # notify the user, each battery has its own charge
    print(f"small: {small_battery.percent} %")
    print(f"large: {large_battery.percent} %")


if __name__ == "__main__":
    main()
