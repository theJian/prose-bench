"""Generate passwords for callers such as the Tkinter window in `main`.

`PasswordGenerator` takes the selected character groups and returns either
a password or a message that the caller can display directly.
"""

import string
import random
import sys

class PasswordGenerator:
    """Generate passwords from the character groups selected for each call."""

    def __init__(self):
        pass

    def generate_random_password(self, min_length=8, max_length=16, fixed_length=8, lowercase=False, uppercase=False, digits=False, special_characters=False):
        """Return a random password drawn from the enabled character groups.

        The length is chosen from `min_length` through `max_length`, inclusive,
        regardless of `fixed_length`. If generation raises an exception,
        return `"Error: No options selected"`.

        All enabled groups form one pool. Each position is sampled independently,
        so characters can repeat and some enabled groups may be absent.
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
