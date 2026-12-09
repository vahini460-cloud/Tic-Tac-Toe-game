
import tkinter as tk
from tkinter import messagebox

# COLORS
BG = "#F8E8F2"
PINK = "#F4A7C5"
BLUE = "#A9D6F5"
PURPLE = "#C8B6F0"
DARK = "#514568"
WHITE = "#FFFFFF"
GREEN = "#B7E4C7"

# WINDOW
root = tk.Tk()
root.title("Tic Tac Toe")
root.geometry("380x560")
root.resizable(False, False)
root.configure(bg=BG)

# GAME VARIABLES
board = [""] * 9
current_player = "X"
scores = {"X": 0, "O": 0}
game_over = False

player_names = {"X": "Player X", "O": "Player O"}

# TITLE
tk.Label(
    root, text="TIC TAC TOE",
    font=("Arial", 23, "bold"),
    bg=BG, fg=DARK
).pack(pady=(12, 2))

tk.Label(
    root, text="Let's play together!",
    font=("Arial", 10),
    bg=BG, fg="#8C76A5"
).pack()

# PLAYER NAMES
name_frame = tk.Frame(root, bg=BG)
name_frame.pack(pady=10)

tk.Label(name_frame, text="Player X",
         bg=BG, fg=DARK, font=("Arial", 9, "bold")
         ).grid(row=0, column=0)

tk.Label(name_frame, text="Player O",
         bg=BG, fg=DARK, font=("Arial", 9, "bold")
         ).grid(row=0, column=1)

x_name = tk.Entry(name_frame, width=13,
                  font=("Arial", 10), justify="center")
x_name.insert(0, "Player X")
x_name.grid(row=1, column=0, padx=6, pady=4)

o_name = tk.Entry(name_frame, width=13,
                  font=("Arial", 10), justify="center")
o_name.insert(0, "Player O")
o_name.grid(row=1, column=1, padx=6, pady=4)

# SCOREBOARD
score_frame = tk.Frame(root, bg=BG)
score_frame.pack(pady=8)

x_card = tk.Frame(score_frame, bg=BLUE, padx=22, pady=6)
x_card.grid(row=0, column=0, padx=8)

o_card = tk.Frame(score_frame, bg=PINK, padx=22, pady=6)
o_card.grid(row=0, column=1, padx=8)

x_label = tk.Label(x_card, text="Player X",
                   bg=BLUE, fg=DARK,
                   font=("Arial", 10, "bold"))
x_label.pack()

x_score = tk.Label(x_card, text="0",
                   bg=BLUE, fg=DARK,
                   font=("Arial", 19, "bold"))
x_score.pack()

o_label = tk.Label(o_card, text="Player O",
                   bg=PINK, fg=DARK,
                   font=("Arial", 10, "bold"))
o_label.pack()

o_score = tk.Label(o_card, text="0",
                   bg=PINK, fg=DARK,
                   font=("Arial", 19, "bold"))
o_score.pack()

# TURN DISPLAY
status = tk.Label(
    root, text="Player X's Turn",
    font=("Arial", 12, "bold"),
    bg=BG, fg=DARK
)
status.pack(pady=7)

# GAME BOARD
board_frame = tk.Frame(root, bg=PURPLE, padx=4, pady=4)
board_frame.pack(pady=10)

buttons = []

# UPDATE PLAYER NAMES
def update_names():
    player_names["X"] = x_name.get().strip() or "Player X"
    player_names["O"] = o_name.get().strip() or "Player O"

    x_label.config(text=player_names["X"])
    o_label.config(text=player_names["O"])

# UPDATE TURN
def update_status():
    status.config(text=f"{player_names[current_player]}'s Turn")

# CHECK WINNER
def check_winner():

    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for combo in winning_combinations:
        a, b, c = combo

        if board[a] == board[b] == board[c] != "":
            return combo

    return None

# BUTTON CLICK
def button_click(index):

    global current_player, game_over

    if game_over or board[index] != "":
        return

    update_names()

    board[index] = current_player

    color = BLUE if current_player == "X" else PINK

    buttons[index].config(
        text=current_player,
        bg=color,
        fg=DARK,
        disabledforeground=DARK,
        state="disabled"
    )

    winner = check_winner()

    if winner:
        game_over = True
        scores[current_player] += 1

        x_score.config(text=str(scores["X"]))
        o_score.config(text=str(scores["O"]))

        for i in winner:
            buttons[i].config(bg=GREEN)

        status.config(text=f"{player_names[current_player]} Wins!")

        messagebox.showinfo(
            "Congratulations!",
            f"{player_names[current_player]} wins!"
        )

    elif "" not in board:
        game_over = True
        status.config(text="It's a Draw!")
        messagebox.showinfo("Game Over", "It's a Draw!")

    else:
        current_player = "O" if current_player == "X" else "X"
        update_status()

# CREATE GAME BUTTONS
for i in range(9):

    btn = tk.Button(
        board_frame,
        text="",
        font=("Arial", 25, "bold"),
        width=4,
        height=1,
        bg=WHITE,
        fg=DARK,
        activebackground=PURPLE,
        relief="flat",
        cursor="hand2",
        command=lambda i=i: button_click(i)
    )

    btn.grid(row=i // 3, column=i % 3, padx=3, pady=3)
    buttons.append(btn)

# NEW GAME
def new_game():

    global board, current_player, game_over

    board = [""] * 9
    current_player = "X"
    game_over = False

    for btn in buttons:
        btn.config(text="", bg=WHITE, state="normal")

    update_names()
    update_status()

# RESET SCORE
def reset_score():

    global scores

    scores = {"X": 0, "O": 0}

    x_score.config(text="0")
    o_score.config(text="0")

    new_game()

# CONTROL BUTTONS
control_frame = tk.Frame(root, bg=BG)
control_frame.pack(pady=12)

tk.Button(
    control_frame,
    text="New Game",
    font=("Arial", 10, "bold"),
    bg=PURPLE,
    fg=DARK,
    width=12,
    relief="flat",
    cursor="hand2",
    command=new_game
).grid(row=0, column=0, padx=6)

tk.Button(
    control_frame,
    text="Reset Score",
    font=("Arial", 10, "bold"),
    bg=PINK,
    fg=DARK,
    width=12,
    relief="flat",
    cursor="hand2",
    command=reset_score
).grid(row=0, column=1, padx=6)

# FOOTER
tk.Label(
    root,
    text="Made with Python | Have Fun!",
    font=("Arial", 9),
    bg=BG,
    fg="#927DA8"
).pack(pady=8)

# START APPLICATION
update_status()
root.mainloop()
