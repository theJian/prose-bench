"""Generate passwords from ASCII character sets with `PasswordGenerator`."""

import string
import random
import sys

class PasswordGenerator:
    """Use the length bounds and character sets supplied with each call."""

    def __init__(self):
        pass

    def generate_random_password(self, min_length=8, max_length=16, fixed_length=8, lowercase=False, uppercase=False, digits=False, special_characters=False):
        """Return a password with a random length between `min_length` and `max_length`, inclusive.

        The character-set flags add characters to a shared pool. Each position
        is drawn independently from that pool, so characters may repeat and an
        enabled set may be absent from the result. `fixed_length` is unused.

        Return `"Error: No options selected"` if generation raises an exception,
        including a draw from an empty pool when the chosen length is positive.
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
