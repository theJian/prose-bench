"""Generate passwords with `PasswordGenerator.generate_random_password`."""

import string
import random
import sys

class PasswordGenerator:
    """Generate passwords from caller-selected character groups."""

    def __init__(self):
        pass

    def generate_random_password(self, min_length=8, max_length=16, fixed_length=8, lowercase=False, uppercase=False, digits=False, special_characters=False):
        """Return a password with a random length from `min_length` through
        `max_length`, inclusive. `fixed_length` is unused.

        The flags `lowercase`, `uppercase`, `digits`, and `special_characters`
        add ASCII lowercase letters, uppercase letters, digits, and punctuation
        to a shared pool. Each draw is independent, so characters can repeat
        and a selected group can be absent from the password.

        If generation raises an error, return the display text
        `"Error: No options selected"`. This includes drawing from an empty
        pool for a positive length or receiving an invalid length range.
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
