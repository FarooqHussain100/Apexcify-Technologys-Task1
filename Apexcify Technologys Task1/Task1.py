import tkinter as tk
import random
from collections import Counter

# ---------------- AI ---------------- #
class AIOpponent:
    def __init__(self):
        self.history = []

    def predict(self):
        if len(self.history) < 3:
            return random.choice(["Rock", "Paper", "Scissors"])
        return Counter(self.history).most_common(1)[0][0]

    def move(self):
        counter = {"Rock": "Paper", "Paper": "Scissors", "Scissors": "Rock"}
        if random.random() < 0.7:
            return counter[self.predict()]
        return random.choice(["Rock", "Paper", "Scissors"])


# ---------------- Game ---------------- #
def winner(user, ai):
    if user == ai:
        return "Draw"
    elif (user == "Rock" and ai == "Scissors") or \
         (user == "Paper" and ai == "Rock") or \
         (user == "Scissors" and ai == "Paper"):
        return "You Win"
    else:
        return "AI Wins"


# ---------------- UI ---------------- #
class Game:
    def __init__(self, root):
        self.root = root
        self.root.title("RPS AI PRO")
        self.root.geometry("500x600")
        self.root.configure(bg="#000000")

        self.ai = AIOpponent()
        self.user_score = 0
        self.ai_score = 0

        # Title
        tk.Label(root, text="ROCK PAPER SCISSORS",
                 font=("Helvetica", 20, "bold"),
                 fg="#00FFCC", bg="#000000").pack(pady=20)

        # Result
        self.result = tk.Label(root, text="Make Your Move",
                               font=("Helvetica", 14),
                               fg="white", bg="#000000")
        self.result.pack(pady=10)

        # Choices
        self.choices = tk.Label(root, text="",
                                font=("Helvetica", 12),
                                fg="#AAAAAA", bg="#000000")
        self.choices.pack(pady=10)

        # Score
        self.score = tk.Label(root, text="You: 0 | AI: 0",
                              font=("Helvetica", 14, "bold"),
                              fg="#FFD700", bg="#000000")
        self.score.pack(pady=20)

        # Buttons Frame
        frame = tk.Frame(root, bg="#000000")
        frame.pack(pady=30)

        self.create_btn(frame, "✊", "Rock", 0)
        self.create_btn(frame, "✋", "Paper", 1)
        self.create_btn(frame, "✌", "Scissors", 2)

        # Reset
        tk.Button(root, text="RESET",
                  command=self.reset,
                  font=("Helvetica", 10, "bold"),
                  bg="#111111", fg="white",
                  activebackground="#333333",
                  relief="flat", padx=20, pady=10).pack(pady=20)

    def create_btn(self, parent, text, move, col):
        btn = tk.Label(parent, text=text,
                       font=("Helvetica", 30),
                       bg="#111111", fg="white",
                       width=4, height=2)

        btn.grid(row=0, column=col, padx=15)

        # Hover effect
        btn.bind("<Enter>", lambda e: btn.config(bg="#00FFCC", fg="black"))
        btn.bind("<Leave>", lambda e: btn.config(bg="#111111", fg="white"))

        btn.bind("<Button-1>", lambda e: self.play(move))

    def play(self, user):
        ai = self.ai.move()
        self.ai.history.append(user)

        result = winner(user, ai)

        if result == "You Win":
            self.user_score += 1
        elif result == "AI Wins":
            self.ai_score += 1

        self.result.config(text=result, fg="#00FFCC" if result=="You Win" else "#FF4444")
        self.choices.config(text=f"You: {user}  |  AI: {ai}")
        self.score.config(text=f"You: {self.user_score} | AI: {self.ai_score}")

    def reset(self):
        self.user_score = 0
        self.ai_score = 0
        self.ai.history = []
        self.score.config(text="You: 0 | AI: 0")
        self.result.config(text="Game Reset", fg="white")
        self.choices.config(text="")


# ---------------- Run ---------------- #
root = tk.Tk()
Game(root)
root.mainloop()