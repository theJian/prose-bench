"""Run ``main.py`` to open the Tkinter password generator window.

Running or importing this script creates the window and enters Tkinter's
event loop once setup completes. To generate passwords without a window,
import ``PasswordGenerator`` from ``password_generator``.

Changing any checkbox calls ``get_password``. It reads the four selection
flags from Tkinter ``BooleanVar`` objects and passes them to
``PasswordGenerator.generate_random_password``. The window label displays
the returned password or error text.
"""

import tkinter as tk

from password_generator import PasswordGenerator

window = tk.Tk()
window.title('Password Generator')
window.geometry('400x200')

password_label = tk.Label(window, bg='white', width=60, text='Click on Generate to generate a password')
password_label.pack()


def get_password():
    """Refresh the result label from the current checkbox selections."""
    display_text = PasswordGenerator().generate_random_password(
        lowercase=lowercase_check.get(),
        uppercase=uppercase_check.get(),
        digits=digit_check.get(),
        special_characters=special_check.get(),
    )
    password_label.config(text=display_text)


lowercase_check = tk.BooleanVar()
uppercase_check = tk.BooleanVar()
digit_check = tk.BooleanVar()
special_check = tk.BooleanVar()

c_lowercase = tk.Checkbutton(window, text='Lowercase', variable=lowercase_check, onvalue=True, offvalue=False, command=get_password)
c_lowercase.pack()
c_uppercase = tk.Checkbutton(window, text='Uppercase', variable=uppercase_check, onvalue=True, offvalue=False, command=get_password)
c_uppercase.pack()
c_digit = tk.Checkbutton(window, text='Digits', variable=digit_check, onvalue=True, offvalue=False, command=get_password)
c_digit.pack()
c_special = tk.Checkbutton(window, text='Special Charaters', variable=special_check, onvalue=True, offvalue=False, command=get_password)
c_special.pack()

window.mainloop()
