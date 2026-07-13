"""
Classic 2-Player Tic-Tac-Toe
-----------------------------
A console-based Tic-Tac-Toe game for two human players.
Players take turns entering a position (1-9) to place their mark.

    1 | 2 | 3
   -----------
    4 | 5 | 6
   -----------
    7 | 8 | 9

Run with: python tic_tac_toe.py
"""


class TicTacToe:
    def __init__(self):
        # Board positions 1-9 mapped to a 9-element list ('1'-'9' initially,
        # so the board can display position numbers as hints).
        self.board = [str(i) for i in range(1, 10)]
        self.current_player = "X"

    def print_board(self):
        b = self.board
        print()
        print(f"   {b[0]} | {b[1]} | {b[2]} ")
        print("  -----------")
        print(f"   {b[3]} | {b[4]} | {b[5]} ")
        print("  -----------")
        print(f"   {b[6]} | {b[7]} | {b[8]} ")
        print()

    def is_valid_move(self, position):
        if not (1 <= position <= 9):
            return False
        return self.board[position - 1] not in ("X", "O")

    def make_move(self, position):
        self.board[position - 1] = self.current_player

    def check_winner(self):
        wins = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
            (0, 4, 8), (2, 4, 6),             # diagonals
        ]
        for a, b, c in wins:
            if self.board[a] == self.board[b] == self.board[c] and self.board[a] in ("X", "O"):
                return self.board[a]
        return None

    def is_draw(self):
        return all(cell in ("X", "O") for cell in self.board) and not self.check_winner()

    def switch_player(self):
        self.current_player = "O" if self.current_player == "X" else "X"

    def get_move_from_player(self):
        while True:
            raw = input(f"Player {self.current_player}, enter a position (1-9): ").strip()
            if not raw.isdigit():
                print("Please enter a number between 1 and 9.")
                continue
            position = int(raw)
            if not (1 <= position <= 9):
                print("Please enter a number between 1 and 9.")
                continue
            if not self.is_valid_move(position):
                print("That spot is already taken. Choose another.")
                continue
            return position

    def play_round(self):
        self.board = [str(i) for i in range(1, 10)]
        self.current_player = "X"
        print("\nNew game! Player X goes first.")
        self.print_board()

        while True:
            position = self.get_move_from_player()
            self.make_move(position)
            self.print_board()

            winner = self.check_winner()
            if winner:
                print(f"🎉 Player {winner} wins! 🎉")
                return winner

            if self.is_draw():
                print("It's a draw!")
                return None

            self.switch_player()

    def play(self):
        print("=" * 30)
        print("   WELCOME TO TIC-TAC-TOE")
        print("=" * 30)

        scores = {"X": 0, "O": 0, "Draws": 0}

        while True:
            result = self.play_round()
            if result is None:
                scores["Draws"] += 1
            else:
                scores[result] += 1

            print(f"Score -> X: {scores['X']}  O: {scores['O']}  Draws: {scores['Draws']}")

            again = input("Play again? (y/n): ").strip().lower()
            if again != "y":
                print("Thanks for playing! Goodbye.")
                break


if __name__ == "__main__":
    game = TicTacToe()
    game.play()