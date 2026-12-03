"""Run the Tkinter password generator.

The window owns four character options. Toggling one calls ``get_password``,
which displays the result from ``PasswordGenerator``. The window and event
loop start when the module loads.
"""

import tkinter as tk

from password_generator import PasswordGenerator

window = tk.Tk()
window.title('Password Generator')
window.geometry('400x200')

password_label = tk.Label(
    window, bg='white', width=60, text='Click on Generate to generate a password'
)
password_label.pack()


def get_password():
    """Read all four checkboxes and replace the label with the generator's reply.

    The label shows either the new password or the generator's error message.
    """
    result = PasswordGenerator().generate_random_password(
        lowercase=lowercase_check.get(),
        uppercase=uppercase_check.get(),
        digits=digit_check.get(),
        special_characters=special_check.get(),
    )
    password_label.config(text=result)


lowercase_check = tk.BooleanVar()
uppercase_check = tk.BooleanVar()
digit_check = tk.BooleanVar()
special_check = tk.BooleanVar()

lowercase_button = tk.Checkbutton(
    window, text='Lowercase', variable=lowercase_check,
    onvalue=True, offvalue=False, command=get_password,
)
lowercase_button.pack()
uppercase_button = tk.Checkbutton(
    window, text='Uppercase', variable=uppercase_check,
    onvalue=True, offvalue=False, command=get_password,
)
uppercase_button.pack()
digit_button = tk.Checkbutton(
    window, text='Digits', variable=digit_check,
    onvalue=True, offvalue=False, command=get_password,
)
digit_button.pack()
special_button = tk.Checkbutton(
    window, text='Special Charaters', variable=special_check,
    onvalue=True, offvalue=False, command=get_password,
)
special_button.pack()

window.mainloop()
