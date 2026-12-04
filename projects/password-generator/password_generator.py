"""Generate password strings from a caller-selected pool of ASCII characters.

PasswordGenerator.generate_random_password chooses a length and samples from
the combined character pool on each call. The generator keeps no state between
calls. It returns either a password or a message suitable for displaying directly.
"""

import string
import random
import sys

class PasswordGenerator:
    """Generate passwords from per-call length bounds and character options."""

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
        """Generate a password using a length chosen between the inclusive bounds.

        Draw characters with replacement from the combined enabled sets, so
        any individual set can be absent from the result. A chosen length of
        zero or less produces an empty string.

        Invalid bounds and an empty pool with a positive chosen length both
        return ``Error: No options selected``. The default call has an empty
        pool because all sets are disabled. The ``fixed_length`` argument is
        accepted and unused.
        """
        try:
            length = random.randint(min_length, max_length)
            character_pool = ''
            if lowercase:
                character_pool += string.ascii_lowercase
            if uppercase:
                character_pool += string.ascii_uppercase
            if digits:
                character_pool += string.digits
            if special_characters:
                character_pool += string.punctuation

            return ''.join(random.choices(character_pool, k=length))

        except:
            return "Error: No options selected"

if __name__ == "__main__":
    print(PasswordGenerator().generate_random_password())
