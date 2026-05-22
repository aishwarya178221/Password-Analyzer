from tkinter import *
from tkinter import messagebox
import re

def check_strength():

    password = entry.get()
    strength = 0

    if len(password) >= 8:
        strength += 1

    if re.search("[A-Z]", password):
        strength += 1

    if re.search("[0-9]", password):
        strength += 1

    if re.search("[@#$%^&*!]", password):
        strength += 1

    if strength == 1:
        result.config(text="Weak Password", fg="red")

    elif strength == 2 or strength == 3:
        result.config(text="Medium Password", fg="orange")

    elif strength == 4:
        result.config(text="Strong Password", fg="green")

    else:
        result.config(text="Very Weak Password", fg="red")


root = Tk()
root.title("Password Strength Analyzer")
root.geometry("400x300")
root.config(bg="white")

title = Label(root, text="Password Strength Analyzer",
              font=("Arial", 16, "bold"), bg="white")
title.pack(pady=20)

entry = Entry(root, width=30, font=("Arial", 14), show="*")
entry.pack(pady=10)

button = Button(root, text="Check Strength",
                font=("Arial", 12),
                bg="blue",
                fg="white",
                command=check_strength)

button.pack(pady=10)

result = Label(root, text="", font=("Arial", 14, "bold"), bg="white")
result.pack(pady=20)

root.mainloop()