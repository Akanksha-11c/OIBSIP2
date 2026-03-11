import tkinter as tk
import random
import string

# password generate function
def generate_password():
    length = int(entry_length.get())

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)

# clear function
def clear_fields():
    entry_length.delete(0, tk.END)
    entry_password.delete(0, tk.END)

# main window
root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("400x300")
root.config(bg="#2c3e50")

# title
title = tk.Label(
    root,
    text="Password Generator",
    font=("Arial",18,"bold"),
    bg="#2c3e50",
    fg="white"
)
title.pack(pady=10)

# length label
label_length = tk.Label(
    root,
    text="Enter Password Length",
    font=("Arial",12),
    bg="#2c3e50",
    fg="white"
)
label_length.pack()

# length entry
entry_length = tk.Entry(root,font=("Arial",12))
entry_length.pack(pady=5)

# generate button
btn_generate = tk.Button(
    root,
    text="Generate Password",
    font=("Arial",12,"bold"),
    bg="#27ae60",
    fg="white",
    command=generate_password
)
btn_generate.pack(pady=10)

# password label
label_password = tk.Label(
    root,
    text="Generated Password",
    font=("Arial",12),
    bg="#2c3e50",
    fg="white"
)
label_password.pack()

# password entry
entry_password = tk.Entry(root,font=("Arial",12),width=25)
entry_password.pack(pady=5)

# clear button
btn_clear = tk.Button(
    root,
    text="Clear",
    font=("Arial",11,"bold"),
    bg="#e74c3c",
    fg="white",
    command=clear_fields
)
btn_clear.pack(pady=10)

root.mainloop()