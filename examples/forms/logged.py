"""
Print a message each time a function is called, with a decorator.
"""

import collections.abc


def logged(function: collections.abc.Callable) -> collections.abc.Callable:
    """
    Get a new function that prints a message and then calls the given function.
    """

    def new_function(*args: object, **kwargs: object) -> object:
        """
        Print the message and call the given function.
        """
        # __name__ is the name of the function, here get_total
        print(f"calling {function.__name__}")

        # *args and **kwargs stand for all arguments, without and with names
        return function(*args, **kwargs)

    return new_function


# the line with @ does the same as get_total = logged(get_total) after the function
@logged
def get_total(price: float, count: int) -> float:
    """
    Get the price of several items that cost the same.
    """
    return price * count


def main() -> None:
    """
    Print the total of an order, the message of the decorator comes first.
    """
    total = get_total(price=2.5, count=4)
    print(f"total: {total}")


if __name__ == "__main__":
    main()
