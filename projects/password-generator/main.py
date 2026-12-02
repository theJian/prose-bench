"""Run the Tkinter interface for generating passwords.

From the project directory, run `python main.py`. Importing this module also
opens the window and starts the Tkinter event loop. For generation alone,
import `PasswordGenerator` from `password_generator`.

Toggling a checkbox calls `get_password`, which passes the selected character
groups to `PasswordGenerator.generate_random_password`. The label displays the
returned password or error message verbatim.
"""

import tkinter as tk

from password_generator import PasswordGenerator

window = tk.Tk()
window.title('Password Generator')
window.geometry('400x200')

result_label = tk.Label(
    window,
    bg='white',
    width=60,
    text='Click on Generate to generate a password',
)
result_label.pack()


def get_password():
    display_text = PasswordGenerator().generate_random_password(
        lowercase=lowercase_enabled.get(),
        uppercase=uppercase_enabled.get(),
        digits=digits_enabled.get(),
        special_characters=special_characters_enabled.get(),
    )
    result_label.config(text=display_text)


lowercase_enabled = tk.BooleanVar()
uppercase_enabled = tk.BooleanVar()
digits_enabled = tk.BooleanVar()
special_characters_enabled = tk.BooleanVar()

lowercase_checkbox = tk.Checkbutton(
    window,
    text='Lowercase',
    variable=lowercase_enabled,
    onvalue=True,
    offvalue=False,
    command=get_password,
)
lowercase_checkbox.pack()
uppercase_checkbox = tk.Checkbutton(
    window,
    text='Uppercase',
    variable=uppercase_enabled,
    onvalue=True,
    offvalue=False,
    command=get_password,
)
uppercase_checkbox.pack()
digits_checkbox = tk.Checkbutton(
    window,
    text='Digits',
    variable=digits_enabled,
    onvalue=True,
    offvalue=False,
    command=get_password,
)
digits_checkbox.pack()
special_characters_checkbox = tk.Checkbutton(
    window,
    text='Special Charaters',
    variable=special_characters_enabled,
    onvalue=True,
    offvalue=False,
    command=get_password,
)
special_characters_checkbox.pack()

window.mainloop()
