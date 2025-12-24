import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password():
    try:
        length = int(length_entry.get())
        if length <= 0:
            messagebox.showerror("Error", "Enter a positive number")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(characters) for _ in range(length))

        result_label.config(text=password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")


window = tk.Tk()
window.title("Password Generator")
window.geometry("400x250")
window.resizable(False, False)


tk.Label(window, text="Password Generator", font=("Arial", 16, "bold")).pack(pady=10)


tk.Label(window, text="Enter Password Length:", font=("Arial", 12)).pack()
length_entry = tk.Entry(window, font=("Arial", 12))
length_entry.pack(pady=5)


tk.Button(window, text="Generate Password", font=("Arial", 12),
          command=generate_password).pack(pady=10)


tk.Label(window, text="Generated Password:", font=("Arial", 12)).pack()
result_label = tk.Label(window, text="", font=("Arial", 12), fg="blue")
result_label.pack(pady=5)


window.mainloop()
