"""Generate password strings independently of the Tkinter interface.

For a string of lowercase letters, call::

    password = PasswordGenerator().generate_random_password(lowercase=True)

Each call supplies its own options. Instances keep no state between calls.
Running this module directly leaves all pools disabled and prints the error
text ``Error: No options selected``.
"""

import string
import random
import sys


class PasswordGenerator:
    def __init__(self):
        pass

    def generate_random_password(
        self, min_length=8, max_length=16, fixed_length=8, lowercase=False,
        uppercase=False, digits=False, special_characters=False,
    ):
        """Return a password string or the error text ``Error: No options selected``.

        Choose a length in characters between ``min_length`` and
        ``max_length`` inclusive (8 to 16 by default). A sampled length of
        zero or less returns an empty string. The ``fixed_length`` argument
        is ignored.

        Each enabled flag adds its ASCII pool to the available characters.
        All flags default to off, and a password may omit an enabled pool.
        Sampling uses Python's non-cryptographic ``random`` module.

        Generation failures return the same error text, including when
        ``min_length`` exceeds ``max_length`` or a positive length is
        sampled with every pool disabled.
        """
        try:
            length = random.randint(min_length, max_length)
            characters = ''
            if lowercase:
                characters += string.ascii_lowercase
            if uppercase:
                characters += string.ascii_uppercase
            if digits:
                characters += string.digits
            if special_characters:
                characters += string.punctuation

            password = ''.join(random.choices(characters, k=length))

            return password

        except:
            return "Error: No options selected"


if __name__ == "__main__":
    print(PasswordGenerator().generate_random_password())
