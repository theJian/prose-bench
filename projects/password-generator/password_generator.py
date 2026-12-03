"""Generate password strings for the Tkinter app through ``PasswordGenerator``.

Each call builds a character pool from the selected groups and draws from it
using Python's non-cryptographic ``random`` module.
"""

import random
import string


class PasswordGenerator:
    """Generate passwords without retaining settings between calls."""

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
        """Return a password of random length within the inclusive bounds.

        Draw each character independently from the enabled ASCII groups, so
        characters can repeat and some enabled groups can be absent. The
        ``fixed_length`` argument is unused.

        Return ``Error: No options selected`` if generation raises, including
        when drawing a positive number of characters from an empty pool or
        when the length range is invalid. A nonpositive length gives an empty
        string.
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
