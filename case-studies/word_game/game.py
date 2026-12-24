"""
Word game: guess the hidden word.
"""

SECRET = "lemon"  # hidden word, the same in every run


def main() -> None:
    """
    Ask for one guess and tell whether it is the hidden word.
    """
    guess = input("Your guess: ")
    if guess == SECRET:
        print("Right!")
    else:
        print("No.")


if __name__ == "__main__":
    main()
