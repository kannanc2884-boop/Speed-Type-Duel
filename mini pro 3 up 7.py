import tkinter as tk
import time

# Word list
WORDS = ["quality", "insane", "technology", "design", "compatible"]

class SpeedTypeTest:
    def __init__(self, root):
        self.root = root
        self.root.title("⌨️ Speed Type Test: Player 1 vs Player 2")
        self.root.geometry("800x600")

        self.players = ["Player 1", "Player 2"]
        self.scores = {player: 0 for player in self.players}
        self.times = {player: 0.0 for player in self.players}
        self.current_player = 0
        self.word_index = 0
        self.start_time = None
        self.game_started = False

        self.themes = {
            "Player 1": {"bg": "#8B0000", "fg": "#FFCCCC"},
            "Player 2": {"bg": "#003366", "fg": "#CCE5FF"}
        }

        # UI Elements
        self.title = tk.Label(root, text="Speed Type Test", font=("Georgia", 28))
        self.title.pack(pady=10)

        self.turn_label = tk.Label(root, text="", font=("Arial", 18))
        self.turn_label.pack()

        self.start_button = tk.Button(root, text="Start Turn", font=("Arial", 16), command=self.start_turn)
        self.start_button.pack(pady=10)

        self.word_label = tk.Label(root, text="", font=("Courier", 32))
        self.word_label.pack(pady=20)

        self.entry = tk.Entry(root, font=("Courier", 20), justify="center", state="disabled")
        self.entry.pack()
        self.entry.bind("<Return>", self.check_word)

        self.feedback = tk.Label(root, text="", font=("Arial", 16))
        self.feedback.pack(pady=10)

        self.score_label = tk.Label(root, text="", font=("Arial", 14))
        self.score_label.pack()

        self.timer_label = tk.Label(root, text="", font=("Arial", 14))
        self.timer_label.pack()

        self.leaderboard = tk.Label(root, text="", font=("Arial", 16), justify="left")
        self.leaderboard.pack(pady=20)

        self.prepare_turn()

    def prepare_turn(self):
        player = self.players[self.current_player]
        theme = self.themes[player]

        self.root.configure(bg=theme["bg"])
        self.title.config(bg=theme["bg"], fg=theme["fg"])
        self.turn_label.config(bg=theme["bg"], fg=theme["fg"], text=f"{player}'s Turn")
        self.word_label.config(bg=theme["bg"], fg="white")
        self.entry.config(state="disabled", bg="white", fg="black")
        self.feedback.config(bg=theme["bg"], fg="lightgreen")
        self.score_label.config(bg=theme["bg"], fg="white")
        self.timer_label.config(bg=theme["bg"], fg="white")
        self.leaderboard.config(bg=theme["bg"], fg="white")

        self.word_index = 0
        self.entry.delete(0, tk.END)
        self.feedback.config(text="")
        self.score_label.config(text="")
        self.timer_label.config(text="")
        self.leaderboard.config(text="")
        self.word_label.config(text="Click 'Start Turn' to begin")
        self.start_button.config(state="normal")
        self.game_started = False

    def start_turn(self):
        self.start_time = time.time()
        self.start_button.config(state="disabled")
        self.entry.config(state="normal")
        self.game_started = True
        self.show_word()

    def show_word(self):
        if self.word_index < len(WORDS):
            self.word_label.config(text=WORDS[self.word_index])
            self.entry.delete(0, tk.END)
        else:
            self.end_turn()

    def check_word(self, event):
        if not self.game_started:
            return

        typed = self.entry.get().strip()
        correct = WORDS[self.word_index]

        if typed == correct:
            self.scores[self.players[self.current_player]] += 1
            self.feedback.config(text="✅ Correct!")
        else:
            self.feedback.config(text=f"❌ Incorrect! Expected: {correct}")

        self.word_index += 1
        self.show_word()

    def end_turn(self):
        elapsed = time.time() - self.start_time
        player = self.players[self.current_player]
        self.times[player] = elapsed
        self.timer_label.config(text=f"{player} completed in {elapsed:.2f} seconds")
        self.feedback.config(text=f"{player} scored {self.scores[player]} out of 5")
        self.update_score()

        self.current_player += 1
        if self.current_player < len(self.players):
            self.root.after(3000, self.prepare_turn)
        else:
            self.root.after(3000, self.show_leaderboard)

    def update_score(self):
        score_text = f"Score — Player 1: {self.scores['Player 1']} | Player 2: {self.scores['Player 2']}"
        self.score_label.config(text=score_text)

    def show_leaderboard(self):
        p1_score = self.scores["Player 1"]
        p2_score = self.scores["Player 2"]
        p1_time = self.times["Player 1"]
        p2_time = self.times["Player 2"]

        if p1_score > p2_score:
            winner = "🏆 Player 1"
        elif p2_score > p1_score:
            winner = "🏆 Player 2"
        else:
            # Tie-breaker: compare time taken
            if p1_time < p2_time:
                winner = "🏆 Player 1 (Faster)"
            elif p2_time < p1_time:
                winner = "🏆 Player 2 (Faster)"
            else:
                winner = "🤝 It's a perfect tie!"

        board = (
            f"🏁 Final Leaderboard\n\n"
            f"Player 1 — Score: {p1_score} / 5 | Time: {p1_time:.2f} sec\n"
            f"Player 2 — Score: {p2_score} / 5 | Time: {p2_time:.2f} sec\n\n"
            f"🎉 Winner: {winner}"
        )
        self.leaderboard.config(text=board)
        self.turn_label.config(text="Test Complete!")
        self.word_label.config(text="")
        self.entry.config(state="disabled")
        self.start_button.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    game = SpeedTypeTest(root)
    root.mainloop()
