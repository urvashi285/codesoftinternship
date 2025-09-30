import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("340x340")
        self.root.resizable(False, False)
        self.root.configure(bg="#ffe5b4")  # Peach background

        title = tk.Label(root, text="🧮 Simple Calculator", font=("Arial", 18, "bold"), bg="#ffe5b4", fg="#1e3a8a")
        title.pack(pady=10)

        tk.Label(root, text="Enter first number:", bg="#ffe5b4", font=("Arial", 12, "bold"), fg="#1e3a8a").pack()
        self.num1_entry = tk.Entry(root, font=("Arial", 12), width=22, relief="solid", bd=1)
        self.num1_entry.pack(pady=5)

        tk.Label(root, text="Enter second number:", bg="#ffe5b4", font=("Arial", 12, "bold"), fg="#1e3a8a").pack()
        self.num2_entry = tk.Entry(root, font=("Arial", 12), width=22, relief="solid", bd=1)
        self.num2_entry.pack(pady=5)

        self.result_label = tk.Label(root, text="Result: ", font=("Arial", 14, "bold"), bg="#ffe5b4", fg="#1e3a8a")
        self.result_label.pack(pady=15)

        btn_frame = tk.Frame(root, bg="#ffe5b4")
        btn_frame.pack(pady=10)

        # Button styles (Blue buttons)
        blue_btn = {
            "bg": "#1e3a8a", "fg": "white",
            "activebackground": "#3b82f6", "activeforeground": "white",
            "width": 10, "height": 2, "font": ("Arial", 11, "bold"),
            "relief": "raised", "bd": 3
        }

        # Buttons
        tk.Button(btn_frame, text="+", command=self.add, **blue_btn).grid(row=0, column=0, padx=8, pady=8)
        tk.Button(btn_frame, text="-", command=self.subtract, **blue_btn).grid(row=0, column=1, padx=8, pady=8)
        tk.Button(btn_frame, text="×", command=self.multiply, **blue_btn).grid(row=1, column=0, padx=8, pady=8)
        tk.Button(btn_frame, text="÷", command=self.divide, **blue_btn).grid(row=1, column=1, padx=8, pady=8)

    def get_numbers(self):
        try:
            num1 = float(self.num1_entry.get())
            num2 = float(self.num2_entry.get())
            return num1, num2
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers!")
            return None, None

    def add(self):
        num1, num2 = self.get_numbers()
        if num1 is not None:
            self.result_label.config(text=f"Result: {num1 + num2}")

    def subtract(self):
        num1, num2 = self.get_numbers()
        if num1 is not None:
            self.result_label.config(text=f"Result: {num1 - num2}")

    def multiply(self):
        num1, num2 = self.get_numbers()
        if num1 is not None:
            self.result_label.config(text=f"Result: {num1 * num2}")

    def divide(self):
        num1, num2 = self.get_numbers()
        if num1 is not None:
            if num2 == 0:
                messagebox.showerror("Error", "Cannot divide by zero!")
            else:
                self.result_label.config(text=f"Result: {num1 / num2}")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

