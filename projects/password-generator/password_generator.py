"""Provide `PasswordGenerator` for callers that choose which characters to draw from."""

import string
import random
import sys

class PasswordGenerator:
    """Generate passwords with options supplied on each call."""

    def __init__(self):
        pass

    def generate_random_password(self, min_length=8, max_length=16, fixed_length=8, lowercase=False, uppercase=False, digits=False, special_characters=False):
        """Return a string drawn from the enabled character groups.

        `min_length` and `max_length` are the inclusive bounds for the random
        length. `fixed_length` is unused. The flags `lowercase`, `uppercase`,
        `digits`, and `special_characters` add ASCII lowercase letters,
        uppercase letters, decimal digits, and punctuation to the pool,
        respectively.

        Each position is sampled independently from the combined pool using
        `random`, so characters can repeat and enabled groups can be absent.
        If generation raises an exception, return `"Error: No options selected"`.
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
