"""
Word game: guess the hidden word.
"""

import marks

SECRET = "lemon"  # hidden word, the same in every run


def main() -> None:
    """
    Ask for one guess, show its marks and tell whether it is the hidden word.
    """
    guess = input("Your guess: ")
    print(f"Marks:      {marks.get_marks(secret=SECRET, guess=guess)}")
    if guess == SECRET:
        print("Right!")
    else:
        print("No.")


if __name__ == "__main__":
    main()
