"""Simple command-line email validation tool.

This script asks the user to enter an email address and checks whether it
matches a basic set of formatting rules using a regular expression.
"""

import re


def validate_email(email: str) -> bool:
    """Return True when the provided value looks like a valid email address.

    The validation checks for:
    - a non-empty address within a reasonable length
    - a correctly structured local part and domain
    - a valid top-level domain
    - the absence of invalid patterns such as consecutive dots
    """
    if not isinstance(email, str):
        return False

    email = email.strip()

    pattern = re.compile(
        r"""
        ^
        (?=.{1,254}$)                                                # total length must be between 1 and 254 characters
        (?!.*\.\.)                                                   # reject consecutive dots anywhere in the address
        ([A-Za-z0-9](?:[A-Za-z0-9._%+-]{0,62}[A-Za-z0-9])?)         # local part: letters/digits plus common symbols
        @                                                            # required separator between local part and domain
        (?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+        # domain labels: letters/digits/hyphens separated by dots
        [A-Za-z]{2,63}$                                              # valid top-level domain
        """,
        re.VERBOSE,
    )

    return bool(pattern.fullmatch(email))

if __name__ == "__main__":
    emails_input = input("Enter one or more email addresses separated by commas: ")
    emails = [email.strip() for email in emails_input.split(",") if email.strip()]

    if not emails:
        print("No email addresses provided.")
    else:
        for email in emails:
            if validate_email(email):
                print(f"{email}: Valid email address.")
            else:
                print(f"{email}: Invalid email address.")