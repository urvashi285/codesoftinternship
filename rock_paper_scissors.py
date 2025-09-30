import tkinter as tk
from tkinter import messagebox
import random

class RPSGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock-Paper-Scissors")
        self.root.geometry("400x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#222831")  # Dark background

        self.choices = ["Rock", "Paper", "Scissors"]
        self.user_score = 0
        self.computer_score = 0

        # Title
        tk.Label(root, text="🪨📄✂️ Rock-Paper-Scissors", font=("Arial", 18, "bold"),
                 bg="#222831", fg="#FFD700").pack(pady=10)

        # Scores
        self.score_label = tk.Label(root, text="Player: 0  |  Computer: 0", font=("Arial", 14),
                                    bg="#222831", fg="white")
        self.score_label.pack(pady=5)

        # Result display
        self.result_label = tk.Label(root, text="Make your move!", font=("Arial", 14, "bold"),
                                     bg="#222831", fg="#FFDDC1")
        self.result_label.pack(pady=20)

        # Buttons
        btn_frame = tk.Frame(root, bg="#222831")
        btn_frame.pack()

        btn_style = {
            "width": 12, "height": 2, "font": ("Arial", 12, "bold"),
            "relief": "raised", "bd": 3
        }

        tk.Button(btn_frame, text="Rock", command=lambda: self.play("Rock"),
                  bg="#FF6B6B", fg="white", activebackground="#FF4757", **btn_style).grid(row=0, column=0, padx=10, pady=10)

        tk.Button(btn_frame, text="Paper", command=lambda: self.play("Paper"),
                  bg="#1E90FF", fg="white", activebackground="#4682B4", **btn_style).grid(row=0, column=1, padx=10, pady=10)

        tk.Button(btn_frame, text="Scissors", command=lambda: self.play("Scissors"),
                  bg="#32CD32", fg="white", activebackground="#228B22", **btn_style).grid(row=0, column=2, padx=10, pady=10)

        # Reset button
        tk.Button(root, text="Reset Game", command=self.reset_game,
                  bg="#FFD700", fg="black", font=("Arial", 12, "bold")).pack(pady=20)

    def play(self, user_choice):
        computer_choice = random.choice(self.choices)

        # Game logic
        if user_choice == computer_choice:
            result = "It's a Tie!"
        elif (user_choice == "Rock" and computer_choice == "Scissors") or \
             (user_choice == "Paper" and computer_choice == "Rock") or \
             (user_choice == "Scissors" and computer_choice == "Paper"):
            result = "You Win!"
            self.user_score += 1
        else:
            result = "You Lose!"
            self.computer_score += 1

        self.result_label.config(
            text=f"You chose {user_choice}, Computer chose {computer_choice}\n{result}"
        )
        self.score_label.config(
            text=f"Player: {self.user_score}  |  Computer: {self.computer_score}"
        )

    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.score_label.config(text="Player: 0  |  Computer: 0")
        self.result_label.config(text="Make your move!")
        messagebox.showinfo("Game Reset", "Scores have been reset!")

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = RPSGame(root)
    root.mainloop()
