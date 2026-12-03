import tkinter as tk
from tkinter import messagebox


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("井字遊戲")
        self.root.resizable(False, False)
        self.root.configure(bg="#f3f5f9")

        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        self.buttons = []

        tk.Label(
            root,
            text="井字遊戲",
            font=("Microsoft JhengHei UI", 22, "bold"),
            bg="#f3f5f9",
            fg="#20283a",
        ).pack(pady=(18, 4))

        self.status = tk.Label(
            root,
            text="輪到 X",
            font=("Microsoft JhengHei UI", 13),
            bg="#f3f5f9",
            fg="#4b5872",
        )
        self.status.pack(pady=(0, 12))

        grid = tk.Frame(root, bg="#f3f5f9")
        grid.pack(padx=18, pady=4)
        for index in range(9):
            button = tk.Button(
                grid,
                text="",
                font=("Arial", 30, "bold"),
                width=4,
                height=2,
                bg="white",
                fg="#3157c8",
                activebackground="#e9efff",
                relief="flat",
                command=lambda i=index: self.play(i),
            )
            button.grid(row=index // 3, column=index % 3, padx=4, pady=4)
            self.buttons.append(button)

        tk.Button(
            root,
            text="重新開始",
            font=("Microsoft JhengHei UI", 11, "bold"),
            bg="#3157c8",
            fg="white",
            activebackground="#2445a8",
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=8,
            command=self.reset,
        ).pack(pady=(12, 18))

    def play(self, index):
        if self.game_over or self.board[index]:
            return

        self.board[index] = self.current_player
        self.buttons[index].config(
            text=self.current_player,
            fg="#3157c8" if self.current_player == "X" else "#e05b47",
            disabledforeground="#3157c8" if self.current_player == "X" else "#e05b47",
            state="disabled",
        )

        winning_line = self.get_winning_line()
        if winning_line:
            self.game_over = True
            self.status.config(text=f"{self.current_player} 勝利！")
            for winning_index in winning_line:
                self.buttons[winning_index].config(bg="#dff3e6")
            for button in self.buttons:
                button.config(state="disabled")
            return

        if all(self.board):
            self.game_over = True
            self.status.config(text="平手！")
            return

        self.current_player = "O" if self.current_player == "X" else "X"
        self.status.config(text=f"輪到 {self.current_player}")

    def get_winning_line(self):
        lines = (
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6),
        )
        for line in lines:
            a, b, c = line
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return line
        return None

    def reset(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        self.status.config(text="輪到 X")
        for button in self.buttons:
            button.config(text="", bg="white", state="normal")


if __name__ == "__main__":
    window = tk.Tk()
    TicTacToe(window)
    window.mainloop()
