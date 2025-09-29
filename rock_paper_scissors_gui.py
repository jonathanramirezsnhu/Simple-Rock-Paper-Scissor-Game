import random
import tkinter as tk
from tkinter import messagebox

VALID_CHOICES = ["rock", "paper", "scissors"]


def determine_winner(user_value, comp_value):
    """Return a tuple (result_text, user_point, comp_point)."""
    if user_value == comp_value:
        return "It's a tie", 0, 0

    wins = {
        0: 2,  # rock beats scissors
        1: 0,  # paper beats rock
        2: 1,  # scissors beats paper
    }

    if wins[user_value] == comp_value:
        return "You Win!", 1, 0
    else:
        return "Computer Wins!", 0, 1


class RPSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rock Paper Scissors")
        self.resizable(False, False)

        self.user_score = 0
        self.comp_score = 0

        header = tk.Label(self, text="Choose Rock, Paper, or Scissors:", font=(None, 14))
        header.grid(row=0, column=0, columnspan=3, padx=10, pady=(10, 0))

        self.result_label = tk.Label(self, text="", font=(None, 12))
        self.result_label.grid(row=1, column=0, columnspan=3, pady=(6, 10))

        btn_rock = tk.Button(self, text="Rock", width=12, command=lambda: self.play(0))
        btn_paper = tk.Button(self, text="Paper", width=12, command=lambda: self.play(1))
        btn_scissors = tk.Button(self, text="Scissors", width=12, command=lambda: self.play(2))

        btn_rock.grid(row=2, column=0, padx=6, pady=6)
        btn_paper.grid(row=2, column=1, padx=6, pady=6)
        btn_scissors.grid(row=2, column=2, padx=6, pady=6)

        self.score_label = tk.Label(self, text=self._score_text(), font=(None, 11))
        self.score_label.grid(row=3, column=0, columnspan=3, pady=(6, 10))

        menu = tk.Menu(self)
        self.config(menu=menu)
        file_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Reset Scores", command=self.reset_scores)
        file_menu.add_separator()
        file_menu.add_command(label="Quit", command=self.quit)

    def _score_text(self):
        return f"You: {self.user_score}    Computer: {self.comp_score}"

    def play(self, user_choice):
        comp_choice = random.randint(0, 2)
        result_text, u_point, c_point = determine_winner(user_choice, comp_choice)

        self.user_score += u_point
        self.comp_score += c_point

        human = VALID_CHOICES[user_choice].capitalize()
        comp = VALID_CHOICES[comp_choice].capitalize()

        self.result_label.config(text=f"You chose {human}. Computer chose {comp}. {result_text}")
        self.score_label.config(text=self._score_text())

    def reset_scores(self):
        if messagebox.askyesno("Reset Scores", "Reset scores to zero?"):
            self.user_score = 0
            self.comp_score = 0
            self.score_label.config(text=self._score_text())
            self.result_label.config(text="")


if __name__ == "__main__":
    app = RPSApp()
    app.mainloop()
