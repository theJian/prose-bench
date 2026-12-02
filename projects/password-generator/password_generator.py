"""Build passwords from caller-selected character groups without Tkinter.

`PasswordGenerator().generate_random_password(lowercase=True)` returns the
password or an error message as a string. This module samples with Python's
`random`, which is unsuitable for generating credentials.
"""

import random
import string


class PasswordGenerator:
    def __init__(self):
        pass

    def generate_random_password(
        self,
        min_length=8,
        max_length=16,
        fixed_length=8,
        lowercase=False,
        uppercase=False,
        digits=False,
        special_characters=False,
    ):
        """Return a random password or an error message as a string.

        Draw a length from `min_length` through `max_length`, inclusive (8 to
        16 by default). The `fixed_length` argument is ignored. Sample characters
        with replacement from one pool of enabled ASCII lowercase letters,
        uppercase letters, digits, and punctuation. A password may omit any
        enabled group. A drawn length of zero or less yields an empty string.

        If generation raises an exception, return "Error: No options selected".
        Reversed bounds such as `min_length=16, max_length=8` produce this
        message, as does a call with all defaults, which leaves the pool empty.
        """

        try:
            password_length = random.randint(min_length, max_length)
            character_pool = ''
            if lowercase:
                character_pool += string.ascii_lowercase
            if uppercase:
                character_pool += string.ascii_uppercase
            if digits:
                character_pool += string.digits
            if special_characters:
                character_pool += string.punctuation
            return ''.join(random.choices(character_pool, k=password_length))

        except:
            return "Error: No options selected"


if __name__ == "__main__":
    print(PasswordGenerator().generate_random_password())
