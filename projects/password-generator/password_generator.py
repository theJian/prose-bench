"""Generate passwords for the Tkinter app through PasswordGenerator."""

import string
import random
import sys

class PasswordGenerator:
    def __init__(self):
        pass

    def generate_random_password(self, min_length=8, max_length=16, fixed_length=8, lowercase=False, uppercase=False, digits=False, special_characters=False):
        """Return a password or the message "Error: No options selected".

        Choose a length between min_length and max_length, inclusive.
        The fixed_length argument is unused. Each Boolean option adds its
        character set to a shared pool. Characters can repeat, and the
        result can omit an enabled set.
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
            # An empty pool or invalid length bounds produce the same message.
            return "Error: No options selected"

if __name__ == "__main__":
    print(PasswordGenerator().generate_random_password())
