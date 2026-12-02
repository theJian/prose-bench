"""Generate random strings from selected ASCII character groups.

Create a `PasswordGenerator` and call its `generate_random_password`
method with one or more groups enabled. It returns the sampled string or
an error message. The Tkinter app in main.py passes its checkbox selections
and displays either result unchanged.
"""

import string
import random
import sys

class PasswordGenerator:
    def __init__(self):
        pass

    def generate_random_password(self, min_length=8, max_length=16, fixed_length=8, lowercase=False, uppercase=False, digits=False, special_characters=False):
        """Draw a length from `min_length` through `max_length`, inclusive.

        Use nonnegative integer bounds for a requested string length.
        A draw of zero or less produces an empty string with any flags.

        The flags add lowercase letters, uppercase letters, digits, or
        punctuation to a shared pool. Characters are sampled with replacement
        using the non-cryptographic `random` module. An enabled group can be
        absent from the result. `fixed_length` is accepted and ignored.

        Returns the generated string, or `"Error: No options selected"`
        when generation raises, including reversed bounds or an empty
        pool for a positive length.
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
