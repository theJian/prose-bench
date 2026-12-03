"""Launch the Tkinter password generator window.

Selecting or clearing a checkbox calls get_password, which reads the Tkinter
BooleanVars and passes their values to PasswordGenerator.generate_random_password
with the default length bounds. The label displays the returned text.

Running or importing this module creates the window and starts Tk's event loop.
"""

import tkinter as tk
from password_generator import PasswordGenerator

window = tk.Tk()
window.title('Password Generator')
window.geometry('400x200')

result_label = tk.Label(
    window, bg='white', width=60, text='Select a checkbox to generate a password'
)
result_label.pack()


def get_password():
    display_text = PasswordGenerator().generate_random_password(
        lowercase=lowercase_check.get(),
        uppercase=uppercase_check.get(),
        digits=digit_check.get(),
        special_characters=special_check.get(),
    )
    result_label.config(text=display_text)


lowercase_check = tk.BooleanVar()
uppercase_check = tk.BooleanVar()
digit_check = tk.BooleanVar()
special_check = tk.BooleanVar()

lowercase_checkbox = tk.Checkbutton(
    window, text='Lowercase', variable=lowercase_check,
    onvalue=True, offvalue=False, command=get_password,
)
lowercase_checkbox.pack()
uppercase_checkbox = tk.Checkbutton(
    window, text='Uppercase', variable=uppercase_check,
    onvalue=True, offvalue=False, command=get_password,
)
uppercase_checkbox.pack()
digits_checkbox = tk.Checkbutton(
    window, text='Digits', variable=digit_check,
    onvalue=True, offvalue=False, command=get_password,
)
digits_checkbox.pack()
special_characters_checkbox = tk.Checkbutton(
    window, text='Special Characters', variable=special_check,
    onvalue=True, offvalue=False, command=get_password,
)
special_characters_checkbox.pack()

window.mainloop()
