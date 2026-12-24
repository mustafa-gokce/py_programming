"""
Check square glass panes after the delivery: their area and the measured sides.
"""

MILLIMETRES_PER_METRE = 1000  # to get metres from millimetres
TOLERANCE = 2  # millimetres that a side may be too long or too short
ORDERED_SIDES = (500, 800, 1250)  # sides of the ordered panes in millimetres
MEASURED_SIDES = (501, 800, 1246)  # sides of the delivered panes in the same order


def get_area(sides: tuple[int, ...]) -> float:
    """
    Get the area of all panes together in square metres.
    """
    # expose the sum of the areas, ** 2 multiplies a value by itself
    return sum((side / MILLIMETRES_PER_METRE) ** 2 for side in sides)


def get_differences(
    ordered_sides: tuple[int, ...],
    measured_sides: tuple[int, ...],
) -> list[int]:
    """
    Get how many millimetres each pane differs from the order, too long or too short.
    """
    # connect each side with its order, strict=True refuses a missing side
    pairs = zip(ordered_sides, measured_sides, strict=True)

    # expose the difference of each pair
    return [abs(side - order) for order, side in pairs]


def is_accepted(differences: list[int]) -> bool:
    """
    Get whether every pane is within the tolerance.
    """
    # expose the answer, all needs every value to be true
    return all(difference <= TOLERANCE for difference in differences)


def main() -> None:
    """
    Print the area of the order, the differences and the result of the check.
    """
    # show the area, round leaves two decimal places
    print("Area in square metres:", round(get_area(ORDERED_SIDES), 2))

    # show the differences, print writes a space between two values
    differences = get_differences(
        ordered_sides=ORDERED_SIDES,
        measured_sides=MEASURED_SIDES,
    )
    print("Differences:", differences)

    # show the result of the check, any needs only one value that is true
    print("One pane is exact:", any(difference == 0 for difference in differences))
    print("All panes are accepted:", is_accepted(differences))


if __name__ == "__main__":
    main()
