"""Generate password text for callers such as the Tkinter window in main.py.

Create a PasswordGenerator and call its generate_random_password method with
the character classes and length bounds you want. With the default length
bounds, enable at least one character class to get a password. The caller owns
the UI and decides how to present the returned text. Running this module
directly uses all defaults and prints the no-options diagnostic.
"""

import string
import random
import sys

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
        """Return a randomly generated password or a diagnostic string.

        Choose a length in characters between the integer bounds min_length
        and max_length, inclusive. The fixed_length argument is ignored.
        Enabled classes form one pool of ASCII letters, digits, and punctuation
        as selected. Each character is drawn with replacement, so a password
        may omit an enabled class. Python's random module selects the length
        and characters, so the result is unsuitable for credentials.

        A sampled length of zero or less yields an empty string. For any
        exception during generation, including invalid bounds or an empty pool
        with a positive sampled length, return "Error: No options selected".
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

            password = ''.join(random.choices(character_pool, k=password_length))

            return password

        except:
            return "Error: No options selected"

if __name__ == "__main__":
    print(PasswordGenerator().generate_random_password())
