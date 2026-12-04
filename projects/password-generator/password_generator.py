"""Generate passwords from selected character groups.

Call `PasswordGenerator.generate_random_password` with the enabled groups
and optional length bounds.
"""

import string
import random
import sys

class PasswordGenerator:
    """Generate passwords without retaining settings between calls."""

    def __init__(self):
        pass

    def generate_random_password(self, min_length=8, max_length=16, fixed_length=8, lowercase=False, uppercase=False, digits=False, special_characters=False):
        """Return a password drawn from the enabled character groups.

        Choose a length uniformly from `min_length` through `max_length`,
        inclusive. `fixed_length` is unused.

        The four flags add ASCII lowercase letters, uppercase letters,
        digits, and punctuation to a shared pool. Each position is sampled
        independently from that pool using Python's `random` module.

        If generation fails, return the string `"Error: No options selected"`.
        """
        try:
            string_size = random.randint(min_length, max_length)
            combination = ''
            if lowercase: combination += string.ascii_lowercase
            if uppercase: combination += string.ascii_uppercase
            if digits: combination += string.digits
            if special_characters: combination += string.punctuation

            password = ''.join(random.choices(combination, k=string_size))

            return password

        except:
            return "Error: No options selected"

if __name__ == "__main__":
    print(PasswordGenerator().generate_random_password())
