import tkinter as tk
import random

# ---------------- SETTINGS ----------------
WORDS = ["python", "network", "internet", "computer", "keyboard", "browser",
         "database", "software", "hardware", "website", "program", "cloud",
         "server", "router", "variable", "function", "algorithm", "monitor"]

MAX_WRONG = 6                 # 6 wrong guesses and the man is hanged
BG = "#1e1e2e"                # background colour
TEXT = "#cdd6f4"              # normal text colour
GREEN = "#a6e3a1"
RED = "#f38ba8"
BLUE = "#89b4fa"

# ---------------- GAME VARIABLES ----------------
word = ""
guessed = []                  # correct letters guessed
wrong = 0                     # number of wrong guesses
letter_buttons = {}           # stores all A-Z buttons

# ---------------- WINDOW ----------------
window = tk.Tk()
window.title("Hangman Game")
window.geometry("600x680")
window.configure(bg=BG)
window.resizable(False, False)

start_frame = tk.Frame(window, bg=BG)
game_frame = tk.Frame(window, bg=BG)


# ---------------- DRAWING THE HANGMAN ----------------
def draw_hangman():
    canvas.delete("all")

    # gallows (always visible)
    canvas.create_line(30, 270, 200, 270, width=5, fill=TEXT)   # base
    canvas.create_line(115, 270, 115, 30, width=5, fill=TEXT)   # pole
    canvas.create_line(115, 30, 230, 30, width=5, fill=TEXT)    # top
    canvas.create_line(230, 30, 230, 70, width=3, fill=TEXT)    # rope

    # body parts appear one by one as wrong guesses increase
    if wrong >= 1:
        canvas.create_oval(205, 70, 255, 120, width=3, outline=RED)      # head
    if wrong >= 2:
        canvas.create_line(230, 120, 230, 190, width=3, fill=RED)        # body
    if wrong >= 3:
        canvas.create_line(230, 135, 195, 165, width=3, fill=RED)        # left arm
    if wrong >= 4:
        canvas.create_line(230, 135, 265, 165, width=3, fill=RED)        # right arm
    if wrong >= 5:
        canvas.create_line(230, 190, 200, 235, width=3, fill=RED)        # left leg
    if wrong >= 6:
        canvas.create_line(230, 190, 260, 235, width=3, fill=RED)        # right leg


# ---------------- UPDATING THE SCREEN ----------------
def update_display():
    shown = ""
    for letter in word:
        if letter in guessed:
            shown += letter.upper() + " "
        else:
            shown += "_ "
    word_label.config(text=shown)
    lives_label.config(text="Lives left: " + "♥ " * (MAX_WRONG - wrong))
    draw_hangman()


def end_game(message, colour):
    message_label.config(text=message, fg=colour)
    for button in letter_buttons.values():
        button.config(state="disabled")
    play_again_button.pack(pady=10)


# ---------------- GAME LOGIC ----------------
def guess(letter):
    global wrong
    button = letter_buttons[letter]
    button.config(state="disabled")

    if letter in word:
        guessed.append(letter)
        button.config(bg=GREEN)
    else:
        wrong += 1
        button.config(bg=RED)

    update_display()

    # check for win
    won = True
    for l in word:
        if l not in guessed:
            won = False
    if won:
        end_game("🎉 YOU WIN! You saved him!", GREEN)
    elif wrong == MAX_WRONG:
        end_game("💀 GAME OVER! The word was: " + word.upper(), RED)


def start_game():
    global word, guessed, wrong
    word = random.choice(WORDS)
    guessed = []
    wrong = 0

    start_frame.pack_forget()
    game_frame.pack()
    play_again_button.pack_forget()
    message_label.config(text="Guess the word!", fg=TEXT)

    for button in letter_buttons.values():
        button.config(state="normal", bg="#45475a")

    update_display()


# ---------------- START SCREEN ----------------
tk.Label(start_frame, text="HANGMAN", font=("Arial", 50, "bold"),
         bg=BG, fg=BLUE).pack(pady=(150, 10))
tk.Label(start_frame, text="Guess the word before the man is hanged!",
         font=("Arial", 14), bg=BG, fg=TEXT).pack(pady=10)
tk.Button(start_frame, text="START", font=("Arial", 24, "bold"),
          bg=GREEN, fg="black", width=10, command=start_game).pack(pady=40)
start_frame.pack()

# ---------------- GAME SCREEN ----------------
canvas = tk.Canvas(game_frame, width=300, height=290, bg=BG, highlightthickness=0)
canvas.pack(pady=5)

lives_label = tk.Label(game_frame, font=("Arial", 16), bg=BG, fg=RED)
lives_label.pack()

word_label = tk.Label(game_frame, font=("Courier", 36, "bold"), bg=BG, fg=TEXT)
word_label.pack(pady=15)

message_label = tk.Label(game_frame, font=("Arial", 16, "bold"), bg=BG, fg=TEXT)
message_label.pack()

# A-Z buttons
keyboard_frame = tk.Frame(game_frame, bg=BG)
keyboard_frame.pack(pady=15)

letters = "abcdefghijklmnopqrstuvwxyz"
for i in range(len(letters)):
    letter = letters[i]
    button = tk.Button(keyboard_frame, text=letter.upper(), width=4, height=2,
                       font=("Arial", 12, "bold"), bg="#45475a", fg="white",
                       command=lambda l=letter: guess(l))
    button.grid(row=i // 9, column=i % 9, padx=3, pady=3)
    letter_buttons[letter] = button

play_again_button = tk.Button(game_frame, text="PLAY AGAIN", font=("Arial", 16, "bold"),
                              bg=BLUE, fg="black", command=start_game)

window.mainloop()
