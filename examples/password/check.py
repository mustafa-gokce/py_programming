"""
Ask for a new password until it keeps all the rules.
"""

import rules


def main() -> None:
    """
    Print every reason against the typed password, and Good. for one without any.
    """
    while True:
        password = input("Password: ")
        reasons = rules.find_reasons(password)
        if not reasons:
            break
        for reason in reasons:
            print(reason)
    print("Good.")


if __name__ == "__main__":
    main()
