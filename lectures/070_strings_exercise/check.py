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

        # there must be no reason against the password
        reasons = rules.get_reasons(password)
        if not reasons:
            break

        # warn the user, with all the reasons together
        for reason in reasons:
            print(reason)

    # notify the user
    print("Good.")


if __name__ == "__main__":
    main()
