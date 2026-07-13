"""
Tic-Tac-Toe — Tkinter Desktop UI
---------------------------------
A graphical front end for the classic 2-player Tic-Tac-Toe game.
Reuses the game logic (TicTacToe class) from tic_tac_toe.py, so both
files must live in the same folder.

Run with: python tic_tac_toe_gui.py
"""

import tkinter as tk
from tkinter import font

from tic_tac_toe import TicTacToe

# ---- Colors & fonts ----------------------------------------------------
BG_COLOR = "#1e1f29"
GRID_COLOR = "#3a3d52"
CELL_BG = "#282a3a"
CELL_BG_HOVER = "#333650"
X_COLOR = "#5dd8ff"
O_COLOR = "#ff6f91"
WIN_COLOR = "#3ddc97"
TEXT_COLOR = "#f2f2f2"
SUBTEXT_COLOR = "#9a9cb5"

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.game = TicTacToe()
        self.buttons = []
        self.game_over = False
        self.scores = {"X": 0, "O": 0, "Draws": 0}

        self.cell_font = font.Font(family="Helvetica", size=36, weight="bold")
        self.status_font = font.Font(family="Helvetica", size=15, weight="bold")
        self.score_font = font.Font(family="Helvetica", size=11)
        self.title_font = font.Font(family="Helvetica", size=20, weight="bold")

        self._build_layout()
        self._new_round()

    # ---- UI construction -------------------------------------------
    def _build_layout(self):
        header = tk.Frame(self.root, bg=BG_COLOR)
        header.pack(pady=(20, 5))

        tk.Label(
            header, text="TIC-TAC-TOE", font=self.title_font,
            bg=BG_COLOR, fg=TEXT_COLOR
        ).pack()

        self.status_label = tk.Label(
            self.root, text="", font=self.status_font, bg=BG_COLOR, fg=TEXT_COLOR
        )
        self.status_label.pack(pady=(5, 15))

        board_frame = tk.Frame(self.root, bg=GRID_COLOR)
        board_frame.pack(padx=20)

        for i in range(9):
            btn = tk.Button(
                board_frame,
                text="",
                font=self.cell_font,
                width=3,
                height=1,
                bg=CELL_BG,
                fg=TEXT_COLOR,
                activebackground=CELL_BG_HOVER,
                bd=0,
                highlightthickness=0,
                relief="flat",
                command=lambda i=i: self._on_cell_click(i),
            )
            row, col = divmod(i, 3)
            btn.grid(row=row, column=col, padx=3, pady=3, ipadx=10, ipady=10)
            self.buttons.append(btn)

        self.score_label = tk.Label(
            self.root, text="", font=self.score_font, bg=BG_COLOR, fg=SUBTEXT_COLOR
        )
        self.score_label.pack(pady=(15, 5))

        btn_frame = tk.Frame(self.root, bg=BG_COLOR)
        btn_frame.pack(pady=(5, 20))

        tk.Button(
            btn_frame, text="New Round", font=self.score_font,
            bg="#4a4d68", fg=TEXT_COLOR, activebackground="#5a5d78",
            bd=0, padx=14, pady=6, command=self._new_round,
        ).grid(row=0, column=0, padx=6)

        tk.Button(
            btn_frame, text="Reset Scores", font=self.score_font,
            bg="#4a4d68", fg=TEXT_COLOR, activebackground="#5a5d78",
            bd=0, padx=14, pady=6, command=self._reset_scores,
        ).grid(row=0, column=1, padx=6)

    # ---- Game flow ---------------------------------------------------
    def _new_round(self):
        self.game = TicTacToe()
        self.game_over = False
        for btn in self.buttons:
            btn.config(text="", state="normal", bg=CELL_BG, fg=TEXT_COLOR)
        self._update_status(f"Player {self.game.current_player}'s turn")
        self._update_score_label()

    def _reset_scores(self):
        self.scores = {"X": 0, "O": 0, "Draws": 0}
        self._new_round()

    def _on_cell_click(self, index):
        if self.game_over:
            return

        position = index + 1
        if not self.game.is_valid_move(position):
            return

        player = self.game.current_player
        self.game.make_move(position)
        self.buttons[index].config(
            text=player,
            fg=X_COLOR if player == "X" else O_COLOR,
            state="disabled",
            disabledforeground=X_COLOR if player == "X" else O_COLOR,
        )

        winner = self.game.check_winner()
        if winner:
            self._end_round(winner)
            return

        if self.game.is_draw():
            self._end_round(None)
            return

        self.game.switch_player()
        self._update_status(f"Player {self.game.current_player}'s turn")

    def _end_round(self, winner):
        self.game_over = True
        for btn in self.buttons:
            btn.config(state="disabled")

        if winner:
            self.scores[winner] += 1
            self._highlight_winning_line()
            self._update_status(f"🎉 Player {winner} wins!")
        else:
            self.scores["Draws"] += 1
            self._update_status("It's a draw!")

        self._update_score_label()

    def _highlight_winning_line(self):
        board = self.game.board
        for a, b, c in WIN_LINES:
            if board[a] == board[b] == board[c] and board[a] in ("X", "O"):
                for idx in (a, b, c):
                    self.buttons[idx].config(bg=WIN_COLOR, disabledforeground=BG_COLOR)
                return

    # ---- Helpers -------------------------------------------------------
    def _update_status(self, text):
        self.status_label.config(text=text)

    def _update_score_label(self):
        s = self.scores
        self.score_label.config(
            text=f"X: {s['X']}     O: {s['O']}     Draws: {s['Draws']}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()