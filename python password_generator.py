import tkinter as tk
from tkinter import messagebox
import random
import string

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("420x370")
        self.root.resizable(False, False)
        self.root.configure(bg="#000000")  # Black background

        # Title
        tk.Label(root, text="🔐 Password Generator", font=("Arial", 18, "bold"), 
                 bg="#000000", fg="#FFD700").pack(pady=10)  # Yellow title

        # Password length input
        tk.Label(root, text="Enter password length:", font=("Arial", 12), 
                 bg="#000000", fg="#FFD700").pack()
        self.length_entry = tk.Entry(root, font=("Arial", 12), width=18)
        self.length_entry.pack(pady=5)

        # Options
        self.include_digits = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)

        tk.Checkbutton(root, text="Include Numbers (0-9)", variable=self.include_digits, 
                       font=("Arial", 11), bg="#000000", fg="#FFD700", selectcolor="#000000").pack(anchor="w", padx=50)
        tk.Checkbutton(root, text="Include Symbols (!@#$%^&*)", variable=self.include_symbols, 
                       font=("Arial", 11), bg="#000000", fg="#FFD700", selectcolor="#000000").pack(anchor="w", padx=50)

        # Password output
        self.password_label = tk.Label(root, text="Your password will appear here", 
                                       font=("Arial", 12, "bold"), bg="#000000", fg="#FF0000", wraplength=380)
        self.password_label.pack(pady=20)

        # Buttons
        btn_frame = tk.Frame(root, bg="#000000")
        btn_frame.pack()

        yellow_btn = {
            "bg": "#FFD700", "fg": "#000000",
            "activebackground": "#FFA500", "activeforeground": "#000000",
            "width": 15, "height": 2, "font": ("Arial", 10, "bold"), "relief": "raised", "bd": 3
        }

        tk.Button(btn_frame, text="Generate Password", command=self.generate_password, **yellow_btn).grid(row=0, column=0, padx=10, pady=5)
        tk.Button(btn_frame, text="Copy to Clipboard", command=self.copy_password, **yellow_btn).grid(row=0, column=1, padx=10, pady=5)

    def generate_password(self):
        try:
            length = int(self.length_entry.get())
            if length < 4:
                messagebox.showwarning("Warning", "Password should be at least 4 characters long!")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
            return

        # Characters pool
        characters = string.ascii_letters
        if self.include_digits.get():
            characters += string.digits
        if self.include_symbols.get():
            characters += "!@#$%^&*()-_=+[]{};:,.<>?/"

        # Generate password
        password = "".join(random.choice(characters) for _ in range(length))
        self.password_label.config(text=password)

    def copy_password(self):
        password = self.password_label.cget("text")
        if password and password != "Your password will appear here":
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Copied", "Password copied to clipboard!")
        else:
            messagebox.showwarning("Warning", "No password to copy!")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
