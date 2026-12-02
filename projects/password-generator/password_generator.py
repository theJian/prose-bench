"""Generate sample passwords for non-security uses without a GUI.

Create a PasswordGenerator and call its generate_random_password method with
positive integer length bounds (min_length <= max_length) and at least one
character-class flag enabled to generate nonempty text. The method returns the
generated text or an error message for the caller to display. Running this
module directly calls the method with all flags disabled and prints the
resulting error message.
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
        """Sample a length from min_length to max_length, inclusive.

        A length of zero or less returns an empty string even with all flags
        disabled. The fixed_length parameter is ignored. Enabled flags add ASCII
        lowercase letters, ASCII uppercase letters, digits, or punctuation to a
        shared pool. Characters are sampled with replacement, so a selected
        class may be absent from the result.

        Python's random module is non-cryptographic. Use the generated text only
        where unpredictability is unnecessary.

        Any exception during generation returns the string
        "Error: No options selected". An empty pool with a positive length and an
        invalid length range both produce this message.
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
