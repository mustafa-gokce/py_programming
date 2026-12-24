"""
Print a message each time a function is called, with a decorator.
"""

import collections.abc


def logged(function: collections.abc.Callable) -> collections.abc.Callable:
    """
    Create a new function that prints a message and then calls the given function.
    """

    def new_function(*args: object, **kwargs: object) -> object:
        """
        Print the message and call the given function.
        """
        # notify the user, __name__ is the name of the function, here get_total
        print(f"calling {function.__name__}")

        # expose the result, *args and **kwargs stand for all arguments
        return function(*args, **kwargs)

    # expose the new function, it takes the place of the given one
    return new_function


# wrap the function, get_total = logged(get_total) after it does the same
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
