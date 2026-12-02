"""Run the Tkinter window for generating sample passwords by character class.

This module creates the window, owns the checkbox state, and starts Tkinter's
event loop at module load. Each checkbox toggle passes all four current
selections to PasswordGenerator.generate_random_password and uses its default
length range. The result label displays the returned password or error text.
"""

import tkinter as tk
from password_generator import PasswordGenerator

window = tk.Tk()
window.title('Password Generator')
window.geometry('400x200')

result_label = tk.Label(window, bg='white', width=60, text='Select a character class to begin')
result_label.pack()


def update_password_label():
    display_text = PasswordGenerator().generate_random_password(
        lowercase=lowercase_selected.get(),
        uppercase=uppercase_selected.get(),
        digits=digits_selected.get(),
        special_characters=special_characters_selected.get(),
    )
    result_label.config(text=display_text)


lowercase_selected = tk.BooleanVar()
uppercase_selected = tk.BooleanVar()
digits_selected = tk.BooleanVar()
special_characters_selected = tk.BooleanVar()

for label, selection in (
    ('Lowercase', lowercase_selected),
    ('Uppercase', uppercase_selected),
    ('Digits', digits_selected),
    ('Special Characters', special_characters_selected),
):
    tk.Checkbutton(
        window,
        text=label,
        variable=selection,
        onvalue=True,
        offvalue=False,
        command=update_password_label,
    ).pack()

window.mainloop()
